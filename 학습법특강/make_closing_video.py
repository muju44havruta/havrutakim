"""특강 마무리 영상 「꿈을 향해, 오늘 바로 시작!」 1분 (큰 자막 + 직접 작곡·합성한 경쾌한 배경음악).
실행: python3 make_closing_video.py
필요: Node.js용 Playwright+Chromium, ffmpeg, numpy, Noto Sans CJK KR, Noto Color Emoji
강의를 마친 뒤 요점을 정리하며 보여 주는 영상이다. 배경음악은 numpy로 직접 만든 곡이라 저작권 걱정이 없다.
"""
import json
import os
import subprocess
import wave

import numpy as np

OUT_DIR = "마무리영상_이미지"
os.makedirs(OUT_DIR, exist_ok=True)
FINAL = "7_마무리영상_오늘바로시작_1분.mp4"
MUTE = "7_마무리영상_오늘바로시작_1분_무음.mp4"
BAR_S = 4 * 60 / 124  # 음악 한 마디(124BPM) = 약 1.94초, 장면을 마디에 맞춰 넘긴다

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1920px;height:1080px;font-family:'Noto Sans CJK KR','Noto Color Emoji',sans-serif;overflow:hidden;
     display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 80px}
.dark{background:#1F2A44;color:#fff}.light{background:#FFF8F0;color:#1F2A44}
.coral{background:#F26B5B;color:#fff}.mint{background:#2EA898;color:#fff}
.s{font-size:76px;font-weight:700;line-height:1.5}
.m{font-size:108px;font-weight:900;line-height:1.4}
.l{font-size:160px;font-weight:900;line-height:1.25}
.y{color:#F2B134}.c{color:#F26B5B}.g{color:#2EA898}.d{color:#9aa3b5}.w{color:#fff}
.e{font-size:170px;line-height:1.2;margin-bottom:20px}
.gap{height:36px}
.box{background:#fff;color:#1F2A44;border-radius:40px;box-shadow:0 10px 30px rgba(31,42,68,.15);
     padding:26px 60px;margin:14px;font-size:84px;font-weight:900;text-align:left;width:1500px}
.road{display:flex;align-items:center;gap:20px;font-size:84px;font-weight:900}
.step{background:#fff;color:#1F2A44;border-radius:32px;padding:26px 40px}
.arr{color:#F2B134;font-size:90px;font-weight:900}
"""


def page(theme, inner):
    return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body class='{theme}'>{inner}</body></html>"


# (배경, 내용, 마디 수) ─ 합계 31마디 = 정확히 60초
SCENES = [
    ("dark", "<div class='e'>✨</div><div class='m'>오늘 배운 것,<br><span class='y'>기억나나요?</span></div>", 2),
    ("light", "<div class='m'>이유가 <span class='c'>‘나’</span>에게 있으면</div>"
              "<div class='l'>공부는 <span class='c'>길</span>이 된다</div>", 3),
    ("dark", "<div class='e'>🧭</div><div class='m'>꿈은 <span class='y'>하고 싶은 일</span></div>"
             "<div class='s'>정답이 아니라 나침반</div>", 3),
    ("dark", "<div class='road'><div class='step'>중1</div><div class='arr'>➜</div><div class='step'>중2</div>"
             "<div class='arr'>➜</div><div class='step'>중3</div><div class='arr'>➜</div>"
             "<div class='step' style='background:#F2B134'>고등학교</div></div><div class='gap'></div>"
             "<div class='s'>꿈이 있어야 <span class='y'>과목도 고를 수 있어요</span></div>", 3),
    ("light", "<div class='box'><span class='c'>①</span> 오늘 배운 것</div>"
              "<div class='box'><span class='g'>②</span> 아직 모르는 것</div>"
              "<div class='box'><span class='y'>③</span> 내일 할 일</div>", 3),
    ("dark", "<div class='e'>📖 💬 ✍️</div><div class='l'><span class='y'>읽고</span> · <span class='g'>나누고</span>"
             " · <span class='c'>쓰기</span></div>", 2),
    ("light", "<div class='s d'>“나는 못해”가 아니라</div><div class='gap'></div>"
              "<div class='l'>“나는 <span class='g'>아직</span> 못해”</div>", 2),
    ("mint", "<div class='e'>📝</div><div class='m'>계획은 <span class='y'>작게</span>,<br>실천은 <span class='y'>매일</span>!</div>"
             "<div class='s'>꿈 카드에 쓴 약속, 꼭 지켜요</div>", 3),
    ("coral", "<div class='m'>내일 말고</div><div class='l'>오늘 밤,<br>바로 시작! 🚀</div>", 2),
    ("dark", "<div class='e'>💪</div><div class='m'>실수해도 괜찮아요.</div>"
             "<div class='m'><span class='y'>도전하는 사람</span>이 자랍니다!</div>", 3),
    ("dark", "<div class='e'>🌱 ➜ 🌳</div><div class='m'>나의 꿈을 이루기 위해</div>"
             "<div class='l y'>공부하자!</div><div class='gap'></div>"
             "<div class='s'>원광여중 1학년 여러분, 파이팅! 💛</div><div class='gap'></div>"
             "<div class='s y' style='font-size:64px'>하브루타 원만이샘이 응원합니다.</div>", 5),
]
SCENES = [(a, b, n * BAR_S) for a, b, n in SCENES]
TOTAL = sum(d for _, _, d in SCENES)
assert abs(TOTAL - 60) < 1e-6, TOTAL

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

# ── 2) 경쾌한 배경음악 (C장조, 124BPM, C-G-Am-F 팝 진행, 직접 작곡) ──
SR = 44100
BPM = 124
BEAT = 60 / BPM
E8 = BEAT / 2
BAR = BEAT * 4
N = int(SR * TOTAL)
rng = np.random.default_rng(1)
L = np.zeros(N)  # 왼쪽
R = np.zeros(N)  # 오른쪽


def hz(name):
    names = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
    n, o = name[:-1], int(name[-1])
    return 440.0 * 2 ** ((names[n] + 12 * (o + 1) - 69) / 12)


def put(sig, start, pan=0.0, gain=1.0):
    a = int(start * SR)
    if a >= N:
        return
    b = min(N, a + len(sig))
    s = sig[:b - a] * gain
    L[a:b] += s * (1 - max(0, pan))
    R[a:b] += s * (1 + min(0, pan))


def env_ad(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(1, t / attack) * np.exp(-t * decay)


def kick():
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 50 + 110 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def clap():
    n = int(0.22 * SR)
    x = rng.standard_normal(n)
    x = np.diff(np.concatenate([[0], x]))  # 밝은 소리 쪽으로
    return x * env_ad(n, 0.002, 22) * 0.5


def hat(open_=False):
    n = int((0.18 if open_ else 0.05) * SR)
    x = np.diff(np.diff(np.concatenate([[0, 0], rng.standard_normal(n)])))
    return x * env_ad(n, 0.001, 18 if open_ else 70) * 0.12


def bass(f, length):
    n = int(length * SR)
    t = np.arange(n) / SR
    w = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.15 * np.sin(6 * np.pi * f * t)
    return w * env_ad(n, 0.005, 6)


def stab(freqs, length):
    n = int(length * SR)
    t = np.arange(n) / SR
    w = sum(sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 6)) for f in freqs)  # 톱니파 비슷한 밝은 소리
    return w * env_ad(n, 0.005, 9) / len(freqs)


def pluck(f, length):
    n = int(length * SR)
    t = np.arange(n) / SR
    w = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 3 * f * t)
    vib = 1 + 0.003 * np.sin(2 * np.pi * 5.5 * t)
    w = np.sin(2 * np.pi * f * np.cumsum(vib) / SR) + 0.45 * np.sin(4 * np.pi * f * np.cumsum(vib) / SR)
    return w * env_ad(n, 0.004, 5.5)


CHORDS = [("C2", ["C4", "E4", "G4"]), ("G1", ["B3", "D4", "G4"]), ("A1", ["A3", "C4", "E4"]), ("F1", ["A3", "C4", "F4"])]
_ = None
MEL_A = [["G4", _, "C5", _, "E5", "D5", "C5", _], ["D5", _, "G4", _, "B4", "C5", "D5", _],
         ["E5", _, "C5", _, "A4", "B4", "C5", _], ["A4", _, "C5", "D5", "E5", _, _, _]]
MEL_B = [["E5", _, "G5", _, "E5", "D5", "C5", "D5"], ["D5", _, "B4", _, "G4", _, "D5", _],
         ["C5", "E5", "A5", _, "G5", "E5", "C5", _], ["F5", "E5", "D5", "C5", "D5", _, _, _]]

n_bars = int(np.ceil(TOTAL / BAR))
for b in range(n_bars):
    t0 = b * BAR
    root, chord = CHORDS[b % 4]
    intro = b < 2
    ending = b >= n_bars - 2
    # 드럼
    for k in range(4):
        if not intro:
            put(kick(), t0 + k * BEAT, gain=0.9)
        if k in (1, 3) and not intro:
            put(clap(), t0 + k * BEAT, pan=0.1)
    for k in range(8):
        put(hat(open_=(k % 2 == 1 and k == 7)), t0 + k * E8, pan=-0.3)
    # 베이스 (8분음표로 통통)
    if not intro:
        for k in range(8):
            f = hz(root) * (2 if k % 4 == 3 else 1)
            put(bass(f, E8 * 0.9), t0 + k * E8, gain=0.45)
    # 화음 (엇박 스타카토)
    for k in range(8):
        if k % 2 == 1:
            put(stab([hz(n) for n in chord], E8 * 0.8), t0 + k * E8, pan=0.25, gain=0.18)
    # 멜로디
    if not intro and not ending:
        mel = (MEL_A if (b // 4) % 2 == 0 else MEL_B)[b % 4]
        for k, note in enumerate(mel):
            if note:
                put(pluck(hz(note), E8 * 2.2), t0 + k * E8, pan=-0.1, gain=0.32)
# 마지막 화음 길게
put(stab([hz(n) for n in ["C4", "E4", "G4", "C5"]], 2.5), (n_bars - 1) * BAR, gain=0.3)

mix = np.stack([L, R], axis=1)
fi, fo = int(0.5 * SR), int(3 * SR)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(1.2 * mix / np.max(np.abs(mix)))  # 부드럽게 눌러 줌
mix = 0.72 * mix / np.max(np.abs(mix))
wav = os.path.abspath("_bgm_tmp.wav")
with wave.open(wav, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())

# ── 3) 영상 합치기 (장면마다 0.4초 페이드, 빠른 템포에 맞춤) ──
inputs, filt = [], []
FPS, cum, prev = 30, 0.0, 0
for i, (f, d) in enumerate(files):
    cum += d
    frames = round(cum * FPS) - prev  # 마디 경계에 프레임을 정확히 맞춘다
    prev += frames
    d = frames / FPS
    inputs += ["-framerate", str(FPS), "-loop", "1", "-t", f"{d:.4f}", "-i", f]
    filt.append(f"[{i}:v]scale=1920:1080,format=yuv420p,fade=t=in:st=0:d=0.4,fade=t=out:st={d - 0.4}:d=0.4[v{i}]")
filt.append("".join(f"[v{i}]" for i in range(len(files))) + f"concat=n={len(files)}:v=1:a=0[out]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-i", wav, "-filter_complex", ";".join(filt),
                "-map", "[out]", "-map", f"{len(files)}:a", "-r", "30", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-t", "60", "-movflags", "+faststart", FINAL], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", FINAL, "-c:v", "copy", "-an", MUTE], check=True)
os.remove(wav)
print("done:", FINAL, MUTE, len(files), "scenes,", round(TOTAL, 2), "s")
