"""특강 여는 영상 「나는 왜 공부할까?」 3분 (자막형 + 직접 만든 배경음악) 생성 스크립트.
실행: python3 make_opening_video.py
필요: Node.js용 Playwright+Chromium, ffmpeg, numpy, Noto Sans CJK KR, Noto Color Emoji
설명 없이 틀어도 이해되도록 화면 글자로만 이야기를 전하고, 배경음악은 numpy로 직접 합성한다(저작권 걱정 없음).
"""
import json
import os
import subprocess
import wave

import numpy as np

OUT_DIR = "여는영상_이미지"
os.makedirs(OUT_DIR, exist_ok=True)
FINAL = "7_여는영상_나는왜공부할까_3분.mp4"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;font-family:'Noto Sans CJK KR','Noto Color Emoji',sans-serif;overflow:hidden;
     display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.dark{background:#1F2A44;color:#fff}.light{background:#FFF8F0;color:#1F2A44}
.s{font-size:58px;font-weight:500;line-height:1.6}
.m{font-size:84px;font-weight:700;line-height:1.45}
.l{font-size:120px;font-weight:900;line-height:1.3}
.y{color:#F2B134}.c{color:#F26B5B}.g{color:#2EA898}.d{color:#8a93a6}
.e{font-size:150px;margin-bottom:30px}
.gap{height:40px}
.pill{display:inline-block;padding:14px 40px;border-radius:60px;margin:12px;font-size:56px;font-weight:700}
.box{background:#fff;border-radius:36px;box-shadow:0 10px 30px rgba(31,42,68,.12);padding:36px 50px;margin:14px;
     font-size:60px;font-weight:700;text-align:left;width:1300px}
.road{display:flex;align-items:center;gap:24px;font-size:52px;font-weight:700}
.step{background:#fff;color:#1F2A44;border-radius:28px;padding:28px 34px;line-height:1.35}
.arr{color:#F2B134;font-size:70px}
.foot{position:absolute;bottom:40px;font-size:28px;color:#8a93a6}
"""


def page(theme, inner):
    return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body class='{theme}'>{inner}</body></html>"


# (테마, 내용, 보여 주는 시간[초]) ─ 합계 180초
SCENES = [
    ("dark", "<div class='s d'>원광여자중학교 1학년 학습법 특강</div><div class='gap'></div>"
             "<div class='l'>나는 왜<br><span class='y'>공부</span>할까?</div>", 9),
    ("dark", "<div class='e'>🙋</div><div class='m'>오늘 아침,<br>‘공부하기 싫다’고 생각한 사람?</div>", 10),
    ("dark", "<div class='m'>괜찮아요.</div><div class='gap'></div>"
             "<div class='s'>이유를 모르는 일은<br>누구에게나 힘들고 지루하니까요.</div>", 11),
    ("light", "<div class='m'>“왜 공부해?”라고 물으면…</div><div class='gap'></div>"
              "<div><span class='pill' style='background:#e5e7eb'>엄마가 하라니까</span>"
              "<span class='pill' style='background:#e5e7eb'>시험 때문에</span>"
              "<span class='pill' style='background:#e5e7eb'>다들 하니까</span></div>", 11),
    ("light", "<div class='m'>이유가 <span class='d'>‘남’</span>에게 있으면<br>공부는 <span class='d'>숙제</span>가 되고,</div>"
              "<div class='gap'></div>"
              "<div class='m'>이유가 <span class='c'>‘나’</span>에게 있으면<br>공부는 <span class='c'>길</span>이 됩니다.</div>", 13),
    ("dark", "<div class='s'>그래서 먼저 찾아야 할 것은</div><div class='gap'></div>"
             "<div class='l y'>나의 꿈</div>", 9),
    ("light", "<div class='s'>꿈은 이름이 아니라 <b>하고 싶은 일</b>이에요</div><div class='gap'></div>"
              "<div class='m'><span class='d'>‘의사’</span> → <span class='c'>‘아픈 사람을 돕는 일’</span></div>"
              "<div class='m'><span class='d'>‘작가’</span> → <span class='c'>‘이야기로 마음을 움직이는 일’</span></div>"
              "<div class='m'><span class='d'>‘개발자’</span> → <span class='c'>‘불편을 기술로 푸는 일’</span></div>", 13),
    ("dark", "<div class='e'>🧭</div><div class='m'>꿈은 정답이 아니라 <span class='y'>나침반</span>.</div>"
             "<div class='gap'></div><div class='s'>바뀌어도 괜찮아요.<br>방향이 생기면, 오늘 공부할 이유가 생깁니다.</div>", 13),
    ("dark", "<div class='s'>나침반을 따라가는 길</div><div class='gap'></div>"
             "<div class='road'><div class='step'>중1<br><span style='font-size:38px'>나를 탐색</span></div><div class='arr'>➜</div>"
             "<div class='step'>중2<br><span style='font-size:38px'>기초 다지기</span></div><div class='arr'>➜</div>"
             "<div class='step'>중3<br><span style='font-size:38px'>고교 선택</span></div><div class='arr'>➜</div>"
             "<div class='step' style='background:#F2B134'>고등학교<br><span style='font-size:38px'>내가 고르는 과목</span></div></div>"
             "<div class='gap'></div><div class='s'>고교학점제 시대, <span class='y'>꿈이 있어야 과목을 고를 수 있어요</span></div>", 14),
    ("light", "<div class='m'>그 길은 거창하지 않아요.</div><div class='gap'></div>"
              "<div class='l'>오늘 밤, <span class='c'>세 줄</span>.</div>", 9),
    ("light", "<div class='box'><span class='c'>①</span> 오늘 배운 것 하나</div>"
              "<div class='box'><span class='g'>②</span> 아직 모르는 것 하나</div>"
              "<div class='box'><span class='y'>③</span> 내일 할 일 하나</div>"
              "<div class='gap'></div><div class='s'>내가 무엇을 모르는지 아는 힘, <b>메타인지</b>가 자랍니다</div>", 14),
    ("dark", "<div class='e'>📖 💬 ✍️</div><div class='m'>그리고 <span class='y'>읽고</span>, "
             "<span class='g'>나누고</span>, <span class='c'>쓰기</span>.</div><div class='gap'></div>"
             "<div class='s'>남의 생각을 빌려 오고, 친구와 부딪혀 보고,<br>마침내 나의 생각으로 만드는 공부</div>", 13),
    ("light", "<div class='s'>잘 안 될 때는 이렇게 말해요</div><div class='gap'></div>"
              "<div class='m'><span class='d'>“나는 못해”</span></div><div class='arr'>⬇</div>"
              "<div class='l'>“나는 <span class='g'>아직</span> 못해”</div>", 14),
    ("dark", "<div class='m'>여러분의 꿈은<br>어떤 <span class='y'>‘하고 싶은 일’</span>인가요?</div>"
             "<div class='gap'></div><div class='s'>오늘, 그 답을 함께 찾아봅시다.</div>", 12),
    ("dark", "<div class='e'>🌱 ➜ 🌳</div><div class='l'>나의 꿈을 이루기 위해<br><span class='y'>공부하자</span></div>"
             "<div class='gap'></div><div class='s'>꿈 → 목표 → 오늘의 세 줄</div>", 15),
]
TOTAL = sum(d for _, _, d in SCENES)
assert TOTAL == 180, TOTAL

# ── 1) 장면 이미지 ──
jobs, files = [], []
for i, (theme, inner, dur) in enumerate(SCENES, 1):
    h = os.path.abspath(f"{OUT_DIR}/장면{i:02d}.html")
    with open(h, "w", encoding="utf-8") as fh:
        fh.write(page(theme, inner))
    png = os.path.abspath(f"{OUT_DIR}/장면{i:02d}.png")
    jobs.append([h, png])
    files.append((png, dur))
JS = """const {chromium}=require('playwright');(async()=>{const jobs=JSON.parse(process.argv[1]);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [h,o] of jobs){await p.goto('file://'+h);await p.waitForTimeout(300);await p.screenshot({path:o});}
await b.close();})();"""
env = dict(os.environ, NODE_PATH=subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip())
subprocess.run(["node", "-e", JS, json.dumps(jobs)], check=True, env=env)
for h, _ in jobs:
    os.remove(h)

# ── 2) 배경음악: 잔잔한 피아노풍 화음 (C - G - Am - F 반복), 직접 합성 ──
SR = 44100
t_total = np.arange(int(SR * TOTAL)) / SR
music = np.zeros_like(t_total)
NOTE = {"C3": 130.81, "G2": 98.00, "A2": 110.00, "F2": 87.31,
        "C4": 261.63, "E4": 329.63, "G4": 392.00, "B3": 246.94, "D4": 293.66, "A3": 220.00, "F4": 349.23}
CHORDS = [("C3", ["C4", "E4", "G4"]), ("G2", ["B3", "D4", "G4"]), ("A2", ["A3", "C4", "E4"]), ("F2", ["A3", "C4", "F4"])]
BAR = 4.0  # 한 화음 4초


def tone(freq, length, decay):
    t = np.arange(int(SR * length)) / SR
    env = np.exp(-t * decay) * np.minimum(1, t / 0.01)
    return env * (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t) + 0.1 * np.sin(6 * np.pi * freq * t))


def add(sig, start):
    a = int(start * SR)
    b = min(len(music), a + len(sig))
    music[a:b] += sig[:b - a]


bar = 0
while bar * BAR < TOTAL:
    root, notes = CHORDS[bar % 4]
    s0 = bar * BAR
    add(0.22 * tone(NOTE[root], BAR + 1.5, 0.9), s0)  # 낮은음
    for k, n in enumerate(notes + notes[1:2]):  # 1초 간격 펼친화음
        add(0.13 * tone(NOTE[n], 2.5, 1.6), s0 + k * 1.0)
    bar += 1
fade = np.ones_like(music)
fi, fo = int(2 * SR), int(4 * SR)
fade[:fi] = np.linspace(0, 1, fi)
fade[-fo:] = np.linspace(1, 0, fo)
music = music * fade
music = 0.5 * music / np.max(np.abs(music))
# 간단한 잔향(짧은 지연 합성)
for delay, gain in [(0.12, 0.25), (0.23, 0.15), (0.37, 0.08)]:
    d = int(delay * SR)
    music[d:] += gain * music[:-d]
music = 0.6 * music / np.max(np.abs(music))
wav = os.path.abspath("_bgm_tmp.wav")
with wave.open(wav, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((music * 32767).astype(np.int16).tobytes())

# ── 3) 영상 합치기 (장면마다 0.7초 페이드) ──
inputs, filt = [], []
for i, (f, d) in enumerate(files):
    inputs += ["-loop", "1", "-t", str(d), "-i", f]
    filt.append(f"[{i}:v]scale=1920:1080,format=yuv420p,fade=t=in:st=0:d=0.7,fade=t=out:st={d - 0.7}:d=0.7[v{i}]")
filt.append("".join(f"[v{i}]" for i in range(len(files))) + f"concat=n={len(files)}:v=1:a=0[out]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-i", wav, "-filter_complex", ";".join(filt),
                "-map", "[out]", "-map", f"{len(files)}:a", "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", FINAL], check=True)
os.remove(wav)
print("done:", FINAL, len(files), "scenes,", TOTAL, "s")
