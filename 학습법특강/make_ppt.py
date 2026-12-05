"""학습법 특강 PPT 생성 스크립트 (python-pptx). 실행: python3 make_ppt.py"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

FONT = "맑은 고딕"
NAVY = RGBColor(0x1F, 0x2A, 0x44)
CORAL = RGBColor(0xF2, 0x6B, 0x5B)
MINT = RGBColor(0x2E, 0xA8, 0x98)
GOLD = RGBColor(0xF2, 0xB1, 0x34)
CREAM = RGBColor(0xFF, 0xF8, 0xF0)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0x5A, 0x60, 0x6E)
ACCENTS = [CORAL, MINT, GOLD, NAVY]

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
W, H = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]


def bg(slide, color):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = color


def text(slide, x, y, w, h, s, size=28, color=NAVY, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    lines = s if isinstance(s, list) else [s]
    lines = [x for line in lines for x in line.split("\n")]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        p.space_after = Pt(size * 0.45) if len(lines) < 4 or isinstance(s, list) else Pt(4)
    return tb


def box(slide, x, y, w, h, fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    s = slide.shapes.add_shape(shape, x, y, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.fill.background()
    s.shadow.inherit = False
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.12
    return s


def notes(slide, s):
    slide.notes_slide.notes_text_frame.text = s


def header(slide, title, tag=None, tag_color=CORAL):
    bg(slide, CREAM)
    box(slide, 0, 0, W, Inches(0.18), tag_color, MSO_SHAPE.RECTANGLE)
    if tag:
        t = box(slide, Inches(0.6), Inches(0.5), Inches(3.4), Inches(0.5), tag_color)
        tf = t.text_frame
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        r = tf.paragraphs[0].add_run()
        r.text = tag
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = FONT, Pt(16), True, WHITE
    text(slide, Inches(0.6), Inches(1.05), Inches(12.1), Inches(1.1), title, 40, NAVY, True)


def bullets(title, items, tag=None, tag_color=CORAL, note="", size=30):
    s = prs.slides.add_slide(BLANK)
    header(s, title, tag, tag_color)
    y = Inches(2.35)
    step = Inches(1.15) if len(items) <= 4 else Inches(0.95)
    for i, it in enumerate(items):
        box(s, Inches(0.8), y + Inches(0.12), Inches(0.28), Inches(0.28), ACCENTS[i % 4], MSO_SHAPE.OVAL)
        text(s, Inches(1.3), y, Inches(11.4), step, it, size, NAVY)
        y += step
    notes(s, note)
    return s


def cards(title, items, tag=None, tag_color=CORAL, note="", body=28, hsize=28):
    """items: list of (heading, body)"""
    s = prs.slides.add_slide(BLANK)
    header(s, title, tag, tag_color)
    n = len(items)
    gap = Inches(0.3)
    cw = int((W - Inches(1.2) - gap * (n - 1)) / n)
    for i, (hd, bd) in enumerate(items):
        x = Inches(0.6) + i * (cw + gap)
        c = ACCENTS[i % 4]
        box(s, x, Inches(2.4), cw, Inches(3.95), WHITE)
        hh = Inches(1.1) if "\n" not in hd else Inches(1.4)
        box(s, x, Inches(2.4), cw, hh, c)
        text(s, x, Inches(2.4), cw, hh, hd, hsize, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
        text(s, x + Inches(0.2), Inches(2.4) + hh, cw - Inches(0.4), Inches(3.95) - hh, bd, body, NAVY,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    notes(s, note)
    return s


def big(title, line1, line2="", tag=None, tag_color=CORAL, note="", color=CORAL):
    s = prs.slides.add_slide(BLANK)
    header(s, title, tag, tag_color)
    text(s, Inches(0.6), Inches(2.7), Inches(12.1), Inches(1.8), line1, 54, color, True,
         PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    if line2:
        text(s, Inches(0.6), Inches(4.7), Inches(12.1), Inches(1.8), line2, 28, GRAY,
             align=PP_ALIGN.CENTER)
    notes(s, note)
    return s


def section(num, title, sub, time, color, note=""):
    s = prs.slides.add_slide(BLANK)
    bg(s, color)
    text(s, Inches(0.9), Inches(1.6), Inches(11), Inches(1), num, 32, WHITE, True)
    text(s, Inches(0.9), Inches(2.5), Inches(11.5), Inches(1.6), title, 60, WHITE, True)
    text(s, Inches(0.9), Inches(4.2), Inches(11.5), Inches(1.2), sub, 28, WHITE)
    text(s, Inches(0.9), Inches(5.6), Inches(11.5), Inches(0.8), time, 22, WHITE)
    notes(s, note)


P1, P2, END = "Part 1 · 꿈과 진로", "Part 2 · 공부법", "마무리"

# 1 표지
s = prs.slides.add_slide(BLANK)
bg(s, NAVY)
box(s, Inches(0.9), Inches(1.5), Inches(1.4), Inches(0.12), CORAL, MSO_SHAPE.RECTANGLE)
text(s, Inches(0.9), Inches(1.8), Inches(11.5), Inches(2.4),
     ["나의 꿈을 이루기 위해", "공부하자"], 60, WHITE, True)
text(s, Inches(0.9), Inches(4.4), Inches(11.5), Inches(0.8),
     "꿈 → 목표 → 오늘의 세 줄", 32, GOLD, True)
text(s, Inches(0.9), Inches(5.6), Inches(11.5), Inches(0.8),
     "원광여자중학교 1학년 학습법 특강", 24, WHITE)
notes(s, "입장 중에는 이 화면을 띄워 둡니다. 활동지(나의 꿈 카드 / 3줄 학습일기)를 미리 나눠 주세요.")

# 2~4 아이스브레이킹
bullets("손 들어 볼까요? 🙋", [
    "오늘 아침 '공부하기 싫다'고 생각한 사람?",
    "하고 싶은 일이 하나라도 있는 사람?",
    "그 일을 위해 지금 무엇을 해야 할지 아는 사람?",
], "아이스브레이킹 3분", MINT,
    "【대본】 첫 질문에는 대부분 손을 듭니다. '정직해서 좋아요!'라며 웃음으로 받으세요. "
    "세 번째 질문에서 손이 줄어드는 것을 짚으며 '오늘 그 답을 같이 찾아봅시다'로 넘어갑니다.")
big("공부 상식 O/X 퀴즈 ①", "머리 좋은 사람이 공부를 잘한다?",
    "정답: X ― 상위권의 비밀은 '내가 모르는 것을 아는 힘'(메타인지)", "아이스브레이킹", MINT,
    "【진행】 O면 두 손을 머리 위로 동그라미, X면 팔로 X. 정답은 Part 2에서 다시 나온다고 예고하세요.")
s = cards("공부 상식 O/X 퀴즈 ②·③", [
    ("② 교과서를 3번 읽는 게\n최고의 복습이다?", "정답: X\n\n책을 덮고 떠올려 보는\n'인출 연습'이\n더 오래 기억된다"),
    ("③ 꿈은 한 번 정하면\n바꾸면 안 된다?", "정답: X\n\n꿈은 정답이 아니라\n나침반!\n바뀌어도 괜찮다"),
], "아이스브레이킹", MINT,
    "【진행】 빠르게 두 문제를 내고, 정답 근거는 본론에서 다룬다고 말합니다. 3분을 넘기지 마세요.")

# 5~13 여는 영상: '아직'의 힘 9장면 (선생님이 넘기며 설명)
import re
import io
import qrcode

TED_URL = "https://www.ted.com/talks/carol_dweck_the_power_of_believing_that_you_can_improve?language=ko"


def scenario_notes(md="4_아직의힘_3분영상_시나리오.md"):
    """시나리오 문서에서 장면별 설명·질문·활동을 읽어 발표자 노트로 쓴다."""
    txt = open(md, encoding="utf-8").read()
    out = []
    for block in re.split(r"\n### ", txt)[1:]:
        block = block.split("\n---")[0]
        title = block.splitlines()[0].strip()
        body = []
        for line in block.splitlines()[1:]:
            line = line.strip()
            if line.startswith("**설명:**"):
                body.append("【설명】 " + line.replace("**설명:**", "").strip())
            elif line.startswith(">"):
                body.append(line.lstrip("> ").replace("**", ""))
        txt_body = re.sub(r"\[\^\d\]", "", "\n".join(body)).replace("**", "")
        out.append(f"{title}\n{txt_body}")
    return out


SCENE_NOTES = scenario_notes()
for i in range(1, 10):
    s = prs.slides.add_slide(BLANK)
    s.shapes.add_picture(f"아직의힘_이미지/장면{i:02d}.png", 0, 0, W, H)
    notes(s, SCENE_NOTES[i - 1] + ("\n\n※ 이 9장(약 3분)은 여는 영상을 대신합니다. 클릭하며 넘기세요." if i == 1 else ""))

# 마지막 장면(13번)에 원본 강연 QR 코드
qr = qrcode.QRCode(border=2, box_size=10)
qr.add_data(TED_URL)
qr.make(fit=True)
buf = io.BytesIO()
qr.make_image(fill_color="black", back_color="white").save(buf, format="PNG")
buf.seek(0)
last = prs.slides[-1]
last.shapes.add_picture(buf, W - Inches(2.05), H - Inches(2.45), Inches(1.6), Inches(1.6))
text(last, W - Inches(3.4), H - Inches(0.82), Inches(3.2), Inches(0.7),
     ["원본 강연이 궁금하면 QR로!", "TED · 캐롤 드웩 (한국어 자막 선택)"], 12, WHITE, True, PP_ALIGN.CENTER)

# 7 목차
cards("오늘의 여정", [
    ("Part 1\n꿈과 진로", "나를 탐구하고\n목표를 정하고\n고등학교를 고른다"),
    ("Part 2\n꿈을 이루는 공부법", "학습일기로 되돌아보고\n읽고·나누고·쓴다"),
    ("마무리\n나의 꿈 카드", "목표 하나,\n겨울방학 약속 하나"),
], None, NAVY, "【대본】 '오늘 나가실 때 꼭 하나는 가져가세요. 바로 오늘 밤 쓸 세 줄입니다.'")

# 8~17 Part 1
section("PART 1", "꿈과 진로", "왜 공부해야 하는지, 나에게서 답을 찾는다", "약 17분", CORAL,
        "Part 1 시작. 진로 탐구 → 목표 → 2·3학년 실천 → 고교 선택 순서로 진행합니다.")
big("꿈은 명사가 아니라 동사", "'의사' → '아픈 사람을 돕는 일'",
    "직업 이름보다 '무엇을 하며 살고 싶은가'를 먼저 생각해 봅시다", P1, CORAL,
    "【대본】 직업은 바뀌고 새로 생깁니다. '하고 싶은 일(동사)'을 찾으면 길이 여러 개 보입니다. "
    "【짝 활동 30초】 '나는 ___하는 사람이 되고 싶다' 빈칸을 짝에게 말해 보기.")
cards("나를 찾는 세 개의 원", [
    ("좋아하는 것", "시간 가는 줄\n모르고 하는 일"),
    ("잘하는 것", "칭찬받거나\n남보다 쉽게 되는 일"),
    ("세상에 필요한 것", "누군가에게\n도움이 되는 일"),
], P1, CORAL,
    "【대본】 세 원이 겹치는 곳에 나의 진로가 있습니다. 활동지 '나의 꿈 카드' 맨 위 칸에 하나씩 적게 합니다.")
cards("진로 탐구, 여기서 시작", [
    ("커리어넷", "진로심리검사\n주니어 진로동영상\ncareer.go.kr"),
    ("고용24·직업정보", "직업별 하는 일\n필요 능력·전망"),
    ("고입정보포털", "고등학교 유형별\n입학 정보\nhischool.go.kr"),
], P1, CORAL,
    "【대본】 이번 겨울방학 과제: 커리어넷 진로심리검사 1회 + 관심 직업 영상 1편 보고 학습일기에 쓰기. "
    "출처: 커리어넷(한국직업능력연구원), 교육부 고입정보포털.", body=26)
big("대략적인 목표 정하기", "꿈은 정답이 아니라 나침반",
    "방향이 생기면 '오늘 공부할 이유'가 생깁니다 · 바뀌어도 괜찮아요", P1, CORAL,
    "【대본】 지금 정하는 목표는 '대략'이면 충분합니다. 예) '사람을 돕는 일 → 보건·교육·복지 분야'. "
    "목표가 있어야 과목을 고르고, 과목을 골라야 공부가 내 것이 됩니다.")
cards("중학교 3년 로드맵", [
    ("1학년 지금", "나를 탐색\n진로검사·독서\n학습일기 시작"),
    ("2학년", "기초 체력의 해\n국·영·수 기초\n독서·토론 습관"),
    ("3학년", "고교 선택의 해\n진로연계교육\n고교 과목 미리 보기"),
], P1, CORAL,
    "【대본】 2022 개정 교육과정에 따라 3학년 2학기에는 고교 진학을 준비하는 '진로연계교육'이 있습니다. "
    "출처: 뉴시스(2022.12.22) 2022 개정 교육과정 보도.")
bullets("고등학교에 왜 갈까?", [
    "꿈으로 가는 길을 '고르는' 곳",
    "더 깊이 배우고, 내 진로 과목을 선택하는 곳",
    "친구·선생님과 생각을 나누며 '나'를 만드는 곳",
], P1, CORAL,
    "【손 들기】 '고등학교는 그냥 가는 곳이다?' 질문 후, 세 가지 이유를 제시합니다.")
cards("고등학교 유형 한눈에 보기", [
    ("일반고", "다양한 과목을\n폭넓게 배우고\n진로 과목 선택"),
    ("특수목적고", "과학·외국어·\n예술·체육 등\n한 분야 집중"),
    ("특성화고·\n마이스터고", "직업 분야 전문\n기술을 배우고\n취업·진학"),
    ("자율고", "학교가 교육과정을\n자율적으로 운영"),
], P1, CORAL,
    "【대본】 더 좋은 학교는 없고 나에게 맞는 학교가 있을 뿐입니다. "
    "정확한 전형·지역 정보는 고입정보포털(hischool.go.kr)과 전북교육청 고입 안내를 확인하세요.", body=24, hsize=24)
bullets("고교학점제: 과목을 내가 고른다", [
    "2025년 고1부터 전면 시행",
    "진로에 따라 듣고 싶은 과목을 선택",
    "진로가 없으면 → 과목도 고를 수 없다!",
], P1, CORAL,
    "【대본】 그래서 중학교 때의 진로 탐색이 중요합니다. 고교 내신은 현재 5등급제(1등급 10%). "
    "여러분이 대입을 치를 무렵(2032학년도)엔 제도가 달라질 수 있으니 '현재 기준'임을 밝혀 주세요. "
    "출처: 교육부 2028 대입제도 개편 확정안(2023.12.27).")
cards("일반고? 직업계고? 선택의 세 가지 기준", [
    ("① 하고 싶은 일", "내 꿈으로 가는\n가장 좋은 길은?"),
    ("② 배우는 방식", "이론·탐구형?\n실습·현장형?"),
    ("③ 적성과 흥미", "검사 결과 +\n부모님·선생님과\n상담"),
], P1, CORAL,
    "【대본】 직업계고도 졸업 후 취업과 진학(선취업 후진학) 모두 가능합니다. "
    "특성화고·마이스터고 정보: 하이파이브(HIFIVE) 포털. 성적이 아니라 '나'를 기준으로 고르자고 강조하세요.")

# 18~25 Part 2
section("PART 2", "꿈을 이루는 공부법", "되돌아보고, 읽고, 나누고, 쓴다", "약 18분", MINT,
        "Part 2 시작. 특강의 핵심입니다. 학습일기(9분) → 독서·토론·논술(9분).")
big("0.1%의 비밀 = 메타인지", "내가 무엇을 모르는지 아는 힘",
    "EBS 〈학교란 무엇인가〉 8부 「0.1%의 비밀」(2010)", P2, MINT,
    "【대본】 상위 0.1% 학생과 일반 학생에게 단어를 외우게 한 뒤 '몇 개를 기억할지' 예측하게 했더니, "
    "상위권은 예측과 실제가 거의 일치했습니다. IQ가 아니라 메타인지의 차이였습니다. "
    "(아이스브레이킹 퀴즈 ① 정답 회수) 가능하면 실험 장면 1~2분 시청.", MINT)
big("하루 15분의 힘", "되돌아본 사람들, 시험 점수 약 23%↑",
    "하버드경영대학원 연구 (Di Stefano 외, 2014) · 배운 것을 글로 정리하며 성찰한 집단", P2, MINT,
    "【대본】 같은 시간을 공부만 한 사람보다, 15분 동안 '오늘 무엇을 배웠지?'를 쓴 사람이 더 잘했습니다. "
    "(정확히는 22.8%, 성인 대상 연구) 출처: HBS Working Paper 14-093.", CORAL)
cards("오늘 밤부터, 3줄 학습일기", [
    ("① 배운 것", "오늘 배운 것\n하나를\n내 말로"),
    ("② 아직 모르는 것", "헷갈린 것\n하나\n(메타인지!)"),
    ("③ 내일 할 것", "모르는 것을\n해결할\n작은 행동 하나"),
], P2, MINT,
    "【활동】 활동지 뒷면에 오늘 특강으로 3줄을 직접 써 보게 합니다(1분). "
    "'아직 모르는 것'을 쓰는 것이 바로 메타인지 훈련이라고 연결하세요.")
bullets("백지 복습: 읽기 3번보다 떠올리기 1번", [
    "책을 덮고, 빈 종이에 떠올려 쓰기",
    "못 쓴 부분 = 내가 모르는 부분",
    "짝에게 30초 설명해 보기",
], P2, MINT,
    "【짝 활동 30초】 오늘 특강에서 기억나는 것 하나를 짝에게 설명. "
    "근거: Roediger & Karpicke(2006), 인출 연습이 다시 읽기보다 장기 기억에 효과적.")
cards("읽고 → 나누고 → 쓴다", [
    ("독서", "남의 생각을\n빌려 오기\n하루 20분"),
    ("토론", "친구와 생각을\n나누고\n부딪혀 보기"),
    ("논술", "그 생각을\n내 글로\n만들기"),
], P2, MINT,
    "【대본】 세 단계는 한 줄로 이어집니다. 책을 읽으면 질문이 생기고, 질문을 나누면 생각이 자라고, "
    "쓰면 그 생각이 내 것이 됩니다. 근거: Graham 외(2020) 쓰기 활동이 교과 학습을 높임(g=0.30).")
bullets("하브루타: 질문하며 짝과 공부하기", [
    "읽은 내용으로 질문 하나 만들기",
    "짝과 묻고 답하고, 다시 묻기",
    "\"왜?\"  \"정말 그럴까?\"  \"다른 생각은?\"",
], P2, MINT,
    "【짝 하브루타 1분】 주제: '나는 왜 공부할까?' 한 사람이 묻고 한 사람이 답한 뒤 바꿉니다. "
    "참고: 전성수, 『부모라면 유대인처럼 하브루타로 교육하라』(2012).")
cards("한 문단 논술 공식", [
    ("주장", "나는 ___라고\n생각한다."),
    ("이유", "왜냐하면\n___ 때문이다."),
    ("예시", "예를 들어\n___."),
], P2, MINT,
    "【대본】 세 문장이면 논술의 시작입니다. 독서 후 학습일기에 한 문단씩 써 보세요. "
    "예) '나는 학습일기가 필요하다고 생각한다. 왜냐하면 모르는 것을 알게 해 주기 때문이다. 예를 들어…'")

# 26~28 마무리
cards("나의 꿈 카드 쓰기", [
    ("나의 꿈(동사)", "나는 ___하는\n사람이 되고 싶다"),
    ("2학년 목표", "기초 과목·독서\n하나씩"),
    ("겨울방학 약속", "3줄 학습일기\n+ 책 한 권"),
], END, NAVY,
    "【활동 2분】 활동지에 적게 한 뒤, 자원자 2~3명이 크게 읽게 합니다. 박수로 응원하세요.")
s = prs.slides.add_slide(BLANK)
bg(s, NAVY)
text(s, Inches(0.6), Inches(1.6), Inches(12.1), Inches(1.4), "꿈  →  목표  →  오늘의 세 줄", 54, GOLD, True,
     PP_ALIGN.CENTER)
text(s, Inches(0.6), Inches(3.3), Inches(12.1), Inches(2.4),
     ["여러분은 실패한 것이 아니라", "'아직' 가는 중입니다."], 40, WHITE, True, PP_ALIGN.CENTER)
text(s, Inches(0.6), Inches(5.8), Inches(12.1), Inches(0.8), "고맙습니다!", 32, WHITE, align=PP_ALIGN.CENTER)
notes(s, "【마무리 대본】 '꿈은 내일 이루는 것이 아니라 오늘 한 줄 쓰는 것에서 시작됩니다.' 여는 영상의 '아직'으로 수미상관.")

s = prs.slides.add_slide(BLANK)
header(s, "참고 자료", None, NAVY)
text(s, Inches(0.6), Inches(2.1), Inches(12.1), Inches(5.2), [
    "Di Stefano, Gino, Pisano & Staats (2014). Making Experience Count. HBS Working Paper 14-093.",
    "Roediger & Karpicke (2006). Test-Enhanced Learning. Psychological Science, 17(3).",
    "Graham, Kiuhara & MacKay (2020). The Effects of Writing on Learning. Review of Educational Research, 90(2).",
    "Dweck, C. (2014). The power of believing that you can improve. TEDxNorrköping / 『마인드셋』(2017).",
    "EBS 다큐프라임 〈학교란 무엇인가〉 8부 「0.1%의 비밀」 (2010.11.29).",
    "교육부 (2023.12.27). 2028 대학입시제도 개편 확정안 / 2022 개정 교육과정.",
    "커리어넷 career.go.kr · 고입정보포털 hischool.go.kr · 하이파이브(HIFIVE) 특성화고·마이스터고 포털",
], 18, GRAY)
notes(s, "출처 슬라이드. 강의 중에는 띄우지 않아도 됩니다.")


# ───────── 바로가기 버튼 ─────────
L = {
    "dweck": "https://www.ted.com/talks/carol_dweck_the_power_of_believing_that_you_can_improve?language=ko",
    "grit": "https://www.ted.com/talks/angela_lee_duckworth_grit_the_power_of_passion_and_perseverance?language=ko",
    "ebs01": "https://docuprime.ebs.co.kr/docuprime/vodReplayView?siteCd=DP&courseId=BP0PAPB0000000005&stepId=02BP0PAPB0000000005&lectId=3062683",
    "ebs_career": "https://www.youtube.com/watch?v=2zBkZ_yGjaE",
    "sebasi": "https://www.youtube.com/watch?v=-hg1InrKVl8",
    "sebasi2": "https://www.youtube.com/watch?v=G7pNiGm4gkg",
    "career": "https://www.career.go.kr",
    "career_jr": "https://career.go.kr/jr",
    "work24": "https://www.work24.go.kr",
    "hischool": "https://www.hischool.go.kr",
    "schoolinfo": "https://www.schoolinfo.go.kr",
    "hifive": "https://www.hifive.go.kr",
    "edu2028": "https://www.korea.kr/briefing/policyBriefingView.do?newsId=156607888",
    "credit": "https://www.newsis.com/view/NISX20250102_0003019022",
    "curr2022": "https://www.newsis.com/view/NISX20221222_0002132631",
    "hbs": "https://www.library.hbs.edu/working-knowledge/reflecting-on-work-improves-job-performance",
    "ssrn": "https://papers.ssrn.com/abstract=2414478",
    "pubmed": "https://pubmed.ncbi.nlm.nih.gov/16507066/",
    "graham": "https://asu.elsevierpure.com/en/publications/the-effects-of-writing-on-learning-in-science-social-studies-and-",
}
VIDEO, SITE, PAPER = CORAL, MINT, NAVY


def button(slide, label, url, x, y, w, color, h=Inches(0.62), size=18):
    b = box(slide, x, y, w, h, color)
    b.click_action.hyperlink.address = url
    tf = b.text_frame
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = FONT, Pt(size), True, WHITE
    return b


def buttons(idx, items, y=Inches(6.6)):
    """idx: 1부터 세는 슬라이드 번호, items: [(라벨, 링크키, 색)] → 오른쪽 아래에 정렬"""
    slide = prs.slides[idx - 1]
    w, gap = Inches(3.3), Inches(0.2)
    x = W - Inches(0.6) - len(items) * w - (len(items) - 1) * gap
    for i, (label, key, color) in enumerate(items):
        button(slide, label, L[key], x + i * (w + gap), y, w, color)


buttons(5, [("▶ 원본 TED 강연", "dweck", VIDEO)], y=Inches(6.7))
button(prs.slides[12], "▶ 원본 TED 강연", L["dweck"], Inches(0.5), Inches(6.7), Inches(3.3), VIDEO)
buttons(16, [("▶ EBS 꿈을 디자인하다", "ebs_career", VIDEO), ("▶ 직업 동영상(커리어넷)", "career_jr", VIDEO)])
buttons(18, [("🔗 커리어넷", "career", SITE), ("🔗 고용24", "work24", SITE), ("🔗 고입정보포털", "hischool", SITE)])
buttons(20, [("📄 2022 개정 교육과정", "curr2022", PAPER)])
buttons(22, [("🔗 고입정보포털", "hischool", SITE), ("🔗 학교알리미", "schoolinfo", SITE)])
buttons(23, [("📄 고교학점제·내신 기사", "credit", PAPER), ("📄 2028 대입 개편(교육부)", "edu2028", PAPER)])
buttons(24, [("🔗 하이파이브(직업계고)", "hifive", SITE), ("🔗 고입정보포털", "hischool", SITE)])
buttons(26, [("▶ EBS 0.1%의 비밀", "ebs01", VIDEO)])
buttons(27, [("📄 하버드 연구 요약", "hbs", PAPER), ("📄 논문(SSRN)", "ssrn", PAPER)])
buttons(29, [("📄 인출 연습 논문", "pubmed", PAPER)])
buttons(30, [("📄 쓰기와 학습 메타분석", "graham", PAPER)])

# 29 바로가기 모음
s = prs.slides.add_slide(BLANK)
header(s, "바로가기 모음", "영상 · 자료", CORAL)
groups = [
    ("영상", VIDEO, [("▶ '아직'의 힘 (TED)", "dweck"), ("▶ 그릿 (TED)", "grit"),
                     ("▶ EBS 0.1%의 비밀", "ebs01"), ("▶ EBS 꿈을 디자인하다", "ebs_career"),
                     ("▶ 세바시 청소년 꿈과 목표", "sebasi"), ("▶ 세바시 평생 공부법", "sebasi2")]),
    ("진로·진학 사이트", SITE, [("🔗 커리어넷", "career"), ("🔗 커리어넷 주니어", "career_jr"),
                         ("🔗 고용24", "work24"), ("🔗 고입정보포털", "hischool"),
                         ("🔗 학교알리미", "schoolinfo"), ("🔗 하이파이브", "hifive")]),
    ("근거 자료", PAPER, [("📄 하버드 성찰 연구", "hbs"), ("📄 인출 연습 논문", "pubmed"),
                      ("📄 쓰기와 학습 논문", "graham"), ("📄 2028 대입 개편", "edu2028"),
                      ("📄 고교학점제 기사", "credit"), ("📄 2022 개정 교육과정", "curr2022")]),
]
colw, gap = Inches(3.85), Inches(0.28)
for c, (title, color, items) in enumerate(groups):
    x = Inches(0.6) + c * (colw + gap)
    text(s, x, Inches(2.05), colw, Inches(0.6), title, 24, color, True)
    for r, (label, key) in enumerate(items):
        button(s, label, L[key], x, Inches(2.75) + r * Inches(0.72), colw, color, Inches(0.58), 18)
notes(s, "슬라이드 쇼에서 버튼을 클릭하면 브라우저가 열립니다. 강당 PC의 인터넷 연결과 로그인 여부를 미리 확인하세요.")

# 참고 자료 슬라이드(28)는 출처 목록이므로 마지막 바로가기 모음 앞에 그대로 둡니다.

out = "2_학습법특강_PPT.pptx"
prs.save(out)
print("saved", out, len(prs.slides), "slides")
