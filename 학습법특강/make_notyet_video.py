"""'아직의 힘' 3분 요약 영상: 장면 이미지(1920x1080 PNG) 9장 + 무음 mp4 생성.
실행: python3 make_notyet_video.py   (필요: Node.js용 Playwright+Chromium, ffmpeg, Noto Sans CJK KR, Noto Color Emoji)
선생님이 시나리오(4_아직의힘_3분영상_시나리오.md)를 읽으며 설명하는 용도로, 영상에는 소리가 없다.
"""
import os
import subprocess
import json

OUT = "아직의힘_이미지"
os.makedirs(OUT, exist_ok=True)

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;background:#FFF8F0;font-family:'Noto Sans CJK KR','Noto Color Emoji',sans-serif;
     color:#1F2A44;position:relative;overflow:hidden}
.top{position:absolute;top:0;left:0;right:0;height:18px;background:#F26B5B}
.no{position:absolute;top:56px;left:90px;background:#F26B5B;color:#fff;font-size:30px;font-weight:700;
    padding:8px 26px;border-radius:40px}
h1{position:absolute;top:130px;left:90px;right:90px;font-size:78px;font-weight:900;letter-spacing:-1px}
.stage{position:absolute;top:290px;left:90px;right:90px;height:560px;display:flex;gap:50px;
       align-items:center;justify-content:center}
.cap{position:absolute;bottom:70px;left:90px;right:90px;font-size:44px;font-weight:700;text-align:center;
     line-height:1.45}
.cap b{color:#F26B5B}
.src{position:absolute;bottom:22px;right:40px;font-size:22px;color:#8a8f99}
.card{background:#fff;border-radius:36px;box-shadow:0 10px 30px rgba(31,42,68,.12);padding:40px;
      display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.emo{font-size:170px;line-height:1.1}
.say{font-size:46px;font-weight:700;margin-top:24px;line-height:1.35}
.tag{font-size:34px;font-weight:700;color:#fff;padding:10px 30px;border-radius:30px;margin-top:26px}
.coral{background:#F26B5B}.mint{background:#2EA898}.gold{background:#F2B134}.navy{background:#1F2A44}.gray{background:#9aa0aa}
.arrow{font-size:110px;color:#F2B134;font-weight:900}
"""


def page(no, title, stage, cap, src=""):
    return f"""<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
<div class='top'></div><div class='no'>{no}</div><h1>{title}</h1>
<div class='stage'>{stage}</div><div class='cap'>{cap}</div><div class='src'>{src}</div></body></html>"""


def neurons(n_links, color):
    """뇌세포 연결을 나타내는 간단한 SVG"""
    import random
    random.seed(7)
    pts = [(random.randint(40, 520), random.randint(40, 380)) for _ in range(14)]
    lines = []
    pairs = [(i, j) for i in range(14) for j in range(i + 1, 14)]
    pairs.sort(key=lambda p: (pts[p[0]][0] - pts[p[1]][0]) ** 2 + (pts[p[0]][1] - pts[p[1]][1]) ** 2)
    for i, j in pairs[:n_links]:
        lines.append(f"<line x1='{pts[i][0]}' y1='{pts[i][1]}' x2='{pts[j][0]}' y2='{pts[j][1]}' "
                     f"stroke='{color}' stroke-width='7' stroke-linecap='round'/>")
    dots = "".join(f"<circle cx='{x}' cy='{y}' r='20' fill='#1F2A44'/>" for x, y in pts)
    return f"<svg width='560' height='420'>{''.join(lines)}{dots}</svg>"


SCENES = []

# 1 제목
SCENES.append(("""<html><head><meta charset='utf-8'><style>""" + CSS + """
.t{position:absolute;inset:0;background:#1F2A44;color:#fff;display:flex;flex-direction:column;
   align-items:center;justify-content:center;text-align:center}
.t .big{font-size:150px;font-weight:900;color:#F2B134}
.t .sub{font-size:58px;font-weight:700;margin-top:30px}
.t .emo2{font-size:140px;margin-bottom:20px}
.t .small{font-size:32px;color:#c9ccd3;margin-top:60px}
</style></head><body><div class='t'>
<div class='emo2'>🌱 ➜ 🌳</div>
<div class='big'>'아직'의 힘</div>
<div class='sub'>실패가 아니라, 아직 가는 중</div>
<div class='small'>캐롤 드웩 교수(미국 스탠퍼드대학교)의 강연 핵심을 우리말로 다시 정리했습니다</div>
</div></body></html>""", 15))

# 2 특별한 성적표
SCENES.append((page("장면 2", "특별한 성적표", """
<div class='card' style='width:620px;height:480px'>
  <div style='font-size:40px;font-weight:700;color:#8a8f99'>📄 성적표</div>
  <div style='font-size:52px;margin-top:30px'>수학 결과</div>
  <div style='font-size:90px;font-weight:900;color:#9aa0aa;text-decoration:line-through;margin-top:10px'>낙제 ✗</div>
</div>
<div class='arrow'>➜</div>
<div class='card' style='width:620px;height:480px;border:8px solid #2EA898'>
  <div style='font-size:40px;font-weight:700;color:#8a8f99'>📄 성적표</div>
  <div style='font-size:52px;margin-top:30px'>수학 결과</div>
  <div style='font-size:100px;font-weight:900;color:#2EA898;margin-top:10px'>아직 ⏳</div>
</div>""", "통과하지 못하면 '낙제' 대신 <b>'아직'</b>이라고 적어 주는 학교가 있어요<br>"
            "'아직' = 나는 지금 <b>배우는 길 위</b>에 있다"), 20))

# 3 두 친구
SCENES.append((page("장면 3", "아주 어려운 문제를 만났을 때", """
<div class='card' style='width:720px;height:520px'>
  <div class='emo'>😄</div>
  <div class='say'>"와, 어렵다!<br>그래서 재밌겠다"</div>
  <div class='tag mint'>성장하는 마음</div>
</div>
<div class='card' style='width:720px;height:520px'>
  <div class='emo'>😣</div>
  <div class='say'>"난 못해…<br>머리가 나쁜가 봐"</div>
  <div class='tag gray'>멈춰 버린 마음</div>
</div>""", "같은 문제 앞에서도 <b>어떤 마음</b>을 갖느냐에 따라 다음 행동이 달라져요"), 25))

# 4 실수 앞의 뇌
SCENES.append((page("장면 4", "실수 앞에서 뇌는?", """
<div class='card' style='width:720px;height:520px;background:#eef0f3'>
  <div class='emo' style='filter:grayscale(1);opacity:.55'>🧠</div>
  <div class='say'>"실수? 못 본 척!"</div>
  <div class='tag gray'>도망가는 뇌</div>
</div>
<div class='card' style='width:720px;height:520px;border:8px solid #F2B134'>
  <div class='emo'>🧠✨</div>
  <div class='say'>"어디서 틀렸지?<br>다시 해 보자"</div>
  <div class='tag gold'>실수를 들여다보는 뇌</div>
</div>""", "성장하는 마음을 가진 학생의 뇌는 실수했을 때 <b>더 활발하게</b> 일하며 배웠어요"), 20))

# 5 뇌는 자란다
SCENES.append((page("장면 5", "뇌는 근육처럼 자라요", f"""
<div class='card' style='width:680px;height:540px;padding:20px'>
  {neurons(6, '#c9ccd3')}
  <div class='tag gray' style='margin-top:6px'>도전하기 전</div>
</div>
<div style='text-align:center'><div class='arrow'>➜</div>
  <div style='font-size:34px;font-weight:700;color:#F2B134'>어려운 것에<br>도전!</div></div>
<div class='card' style='width:680px;height:540px;padding:20px'>
  {neurons(34, '#2EA898')}
  <div class='tag mint' style='margin-top:6px'>도전한 뒤 💪</div>
</div>""", "새롭고 어려운 것에 도전할 때 뇌세포는 <b>새로운 연결</b>을 만들어요<br>"
            "그래서 오늘 어려운 것이 내일은 <b>할 수 있는 것</b>이 됩니다", "※ 이해를 돕기 위한 그림"), 20))

# 6 칭찬의 비밀
SCENES.append((page("장면 6", "칭찬의 비밀", """
<div class='card' style='width:720px;height:500px'>
  <div style='font-size:120px'>🙅</div>
  <div class='say'>"넌 정말 똑똑하구나"</div>
  <div class='tag gray'>타고난 머리를 칭찬</div>
</div>
<div class='card' style='width:720px;height:500px;border:8px solid #F26B5B'>
  <div style='font-size:120px'>👏</div>
  <div class='say'>"다른 방법을 찾아서<br>끝까지 해냈구나!"</div>
  <div class='tag coral'>노력·전략·끈기를 칭찬</div>
</div>""", "결과나 머리보다 <b>과정</b>을 칭찬받은 학생이 더 어려운 문제에 도전했어요"), 20))

# 7 '아직'을 붙여 말하기
rows = [("나는 영어를 못해", "나는 영어를 <b>아직</b> 못해"),
        ("이 문제는 너무 어려워", "이 문제는 <b>아직</b> 어려워"),
        ("나는 꿈이 없어", "나는 꿈을 <b>아직</b> 찾는 중이야")]
row_html = "".join(f"""<div style='display:flex;align-items:center;gap:30px;margin:18px 0'>
  <div class='card' style='width:640px;height:120px;padding:0 30px;font-size:44px;color:#8a8f99'><span>{a}</span></div>
  <div style='font-size:70px;color:#F2B134;font-weight:900'>➜</div>
  <div class='card' style='width:760px;height:120px;padding:0 30px;font-size:48px;font-weight:700;
       border:6px solid #2EA898'><span>{b.replace('<b>', "<b style='color:#2EA898'>")}</span></div></div>""" for a, b in rows)
SCENES.append((page("장면 7", "'아직'을 붙여 말해 봐요", f"<div>{row_html}</div>",
                    "🗣️ 다 함께 큰 소리로 따라 말해 볼까요?"), 25))

# 8 실제로 달라졌어요 (개념도)
svg = """<svg width='1100' height='520' viewBox='0 0 1100 520'>
<line x1='110' y1='440' x2='1040' y2='440' stroke='#1F2A44' stroke-width='5'/>
<line x1='110' y1='60' x2='110' y2='440' stroke='#1F2A44' stroke-width='5'/>
<text x='30' y='70' font-size='30' fill='#1F2A44' font-weight='700'>수학</text>
<text x='30' y='108' font-size='30' fill='#1F2A44' font-weight='700'>성적</text>
<text x='980' y='490' font-size='30' fill='#1F2A44' font-weight='700'>시간 →</text>
<polyline points='130,200 400,280 650,330 1000,380' fill='none' stroke='#9aa0aa' stroke-width='12' stroke-linecap='round'/>
<polyline points='130,200 400,280 650,230 1000,150' fill='none' stroke='#2EA898' stroke-width='14' stroke-linecap='round'/>
<line x1='400' y1='70' x2='400' y2='440' stroke='#F2B134' stroke-width='5' stroke-dasharray='14 10'/>
<text x='415' y='105' font-size='32' fill='#C98A10' font-weight='700'>'뇌는 자란다' 배움</text>
<text x='760' y='135' font-size='34' fill='#2EA898' font-weight='700'>다시 오름 ↗</text>
<text x='760' y='430' font-size='34' fill='#7d838d' font-weight='700'>계속 내려감 ↘</text>
</svg>"""
SCENES.append((page("장면 8", "실제로 달라졌어요", f"<div class='card' style='width:1200px;height:560px'>{svg}</div>",
                    "'뇌는 자란다'를 배운 미국 <b>중학교 1학년(7학년)</b> 학생들은<br>떨어지던 수학 성적이 <b>다시 올랐어요</b>",
                    "개념도 · 출처: Blackwell, Trzesniewski & Dweck (2007), Child Development, 78(1)"), 20))

# 9 마무리
SCENES.append(("""<html><head><meta charset='utf-8'><style>""" + CSS + """
.t{position:absolute;inset:0;background:#1F2A44;color:#fff;display:flex;flex-direction:column;
   align-items:center;justify-content:center;text-align:center}
.t .l1{font-size:56px;font-weight:700}
.t .l2{font-size:96px;font-weight:900;color:#F2B134;margin:30px 0}
.t .l3{font-size:46px;font-weight:700;color:#7fd6c9;margin-top:40px}
</style></head><body><div class='t'>
<div style='font-size:120px'>📄 ➜ ⏳ ➜ 🌳</div>
<div class='l1'>오늘부터 내 마음속 성적표에는</div>
<div class='l2'>'실패' 대신 '아직'</div>
<div class='l3'>꿈 → 목표 → 오늘의 세 줄</div>
</div></body></html>""", 15))

assert sum(d for _, d in SCENES) == 180, sum(d for _, d in SCENES)

files, jobs = [], []
for i, (html, dur) in enumerate(SCENES, 1):
    h = os.path.abspath(f"{OUT}/장면{i:02d}.html")
    with open(h, "w", encoding="utf-8") as fh:
        fh.write(html)
    f = f"{OUT}/장면{i:02d}.png"
    jobs.append([h, os.path.abspath(f)])
    files.append((f, dur))
JS = """const {chromium}=require('playwright');(async()=>{const jobs=JSON.parse(process.argv[1]);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [h,o] of jobs){await p.goto('file://'+h);await p.waitForTimeout(300);await p.screenshot({path:o});}
await b.close();})();"""
env = dict(os.environ, NODE_PATH=subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip())
subprocess.run(["node", "-e", JS, json.dumps(jobs)], check=True, env=env)
for h, _ in jobs:
    os.remove(h)

# 무음 3분 mp4 (장면 사이 0.5초 페이드)
inputs, filt = [], []
for i, (f, d) in enumerate(files):
    inputs += ["-loop", "1", "-t", str(d), "-i", f]
    fade = f"fade=t=in:st=0:d=0.5" + ("" if i == len(files) - 1 else f",fade=t=out:st={d - 0.5}:d=0.5")
    filt.append(f"[{i}:v]scale=1920:1080,format=yuv420p,{fade}[v{i}]")
filt.append("".join(f"[v{i}]" for i in range(len(files))) + f"concat=n={len(files)}:v=1:a=0[out]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt),
                "-map", "[out]", "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                "5_아직의힘_3분영상.mp4"], check=True)
print("done:", len(files), "scenes, 180s")
