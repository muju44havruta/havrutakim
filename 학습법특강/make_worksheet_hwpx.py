"""세 줄 학습일기 활동지(A4 2쪽) HWPX 생성 스크립트. 실행: python3 make_worksheet_hwpx.py
필요 패키지: pip install python-hwpx qrcode
1쪽: 왜 쓸까 + 쓰는 법(예시) + 특강 날 써 보기 + 한 문단 논술(선택)
2쪽: 겨울방학 7일 학습일기 + 일주일 되돌아보기 + 원본 강연 QR
"""
import io

import qrcode
from hwpx.document import HwpxDocument

MM = 283.465
doc = HwpxDocument.new()
doc.page.set_margins(left=int(18 * MM), right=int(18 * MM), top=int(14 * MM), bottom=int(12 * MM),
                     header=int(6 * MM), footer=int(6 * MM))
TW = int(174 * MM)  # 표 너비

G, M = "함초롬돋움", "함초롬바탕"
st = doc.styles
p_c = st.ensure_paragraph_format(alignment="CENTER", line_spacing=130)
p_l = st.ensure_paragraph_format(alignment="LEFT", line_spacing=150)
p_j = st.ensure_paragraph_format(alignment="JUSTIFY", line_spacing=150)
c_title = st.ensure_run(bold=True, size=22, font=G, color="#1F2A44")
c_sub = st.ensure_run(size=11, font=G, color="#F26B5B", bold=True)
c_h = st.ensure_run(bold=True, size=12, font=G, color="#1F2A44")
c_b = st.ensure_run(size=10, font=M)
c_bb = st.ensure_run(size=10, font=M, bold=True)
c_cell_h = st.ensure_run(bold=True, size=10.5, font=G, color="#FFFFFF")
c_cell = st.ensure_run(size=10, font=G)
c_cell_b = st.ensure_run(size=10, font=G, bold=True)
c_ex = st.ensure_run(size=9.5, font=G, color="#6B7280")
c_small = st.ensure_run(size=9, font=G, color="#6B7280")

NAVY, CORAL, MINT, GOLD = "#1F2A44", "#F26B5B", "#2EA898", "#F2B134"
LIGHT = {"coral": "#FDE7E4", "mint": "#E0F4F1", "gold": "#FDF1D8", "gray": "#F3F4F6"}

first = True


def para(pr, parts, page_break=False):
    global first
    if isinstance(parts, str):
        parts = [(parts, c_b)]
    if first:
        p = doc.paragraphs[0]
        p.para_pr_id_ref = pr
        first = False
    else:
        p = doc.add_paragraph("", para_pr_id_ref=pr, include_run=False)
    if page_break:
        p.page_break_before = True
    for t, c in parts:
        p.add_run(t, char_pr_id_ref=c)
    return p


def cell(t, r, c, lines, align=None):
    """lines: [(텍스트, char_pr)] 또는 [[...], [...]] (문단 여러 개)"""
    ce = t.cell(r, c)
    ce.set_text("")
    if lines and not isinstance(lines[0], list):
        lines = [lines]
    for i, runs in enumerate(lines):
        p = ce.paragraphs[0] if i == 0 else ce.add_paragraph("", para_pr_id_ref=p_l)
        p.para_pr_id_ref = align or p_l
        for tx, cp in runs:
            p.add_run(tx, char_pr_id_ref=cp)
    return ce


def table(rows, cols, widths, heights_mm):
    t = doc.add_table(rows, cols, width=TW, para_pr_id_ref=p_c)
    t.set_column_widths(widths)
    t.set_row_heights([int(h * MM) for h in heights_mm])
    t.set_borders(border_width_mm=0.12, color="#9CA3AF")
    return t


def gap():
    para(p_l, [("", c_b)])


# ════════════ 1쪽 ════════════
para(p_c, [("세 줄 학습일기", c_title)])
para(p_c, [("공부 잘하는 사람은 ‘모르는 것’을 압니다 · 꿈 → 목표 → 오늘의 세 줄", c_sub)])
para(p_c, [("원광여자중학교 1학년 (      )반 (      )번   이름 (                    )", c_cell)])
gap()

para(p_l, [("■ 왜 쓸까요?", c_h)])
t = table(1, 1, [1], [24])
t.set_cell_shading(0, 0, LIGHT["gray"])
cell(t, 0, 0, [
    [("• 메타인지: ", c_cell_b), ("내가 무엇을 알고 무엇을 ‘아직’ 모르는지 아는 힘입니다. 공부를 잘하는 학생들의 "
                              "비밀은 머리가 아니라 이 힘이었어요.", c_cell)],
    [("• 하루 15분 되돌아보기: ", c_cell_b), ("배운 것을 글로 정리하며 되돌아본 사람들은 그렇지 않은 사람들보다 "
                                        "시험 성적이 약 23% 높았어요.", c_cell)],
    [("• 떠올려 쓰기: ", c_cell_b), ("교과서를 세 번 다시 읽는 것보다, 책을 덮고 한 번 떠올려 쓰는 것이 더 오래 "
                                  "기억에 남아요.", c_cell)],
])
gap()

para(p_l, [("■ 이렇게 써요 (예시: 오늘 특강)", c_h)])
t = table(4, 3, [22, 36, 62], [8, 13, 13, 13])
for c_, h in enumerate(["줄", "무엇을 쓸까요?", "예시"]):
    t.set_cell_shading(0, c_, NAVY)
    cell(t, 0, c_, [(h, c_cell_h)], p_c)
guide = [
    ("① 배운 것", "coral", "오늘 배운 것 하나를\n‘내 말’로 쓰기", "공부 잘하는 사람은 자기가 모르는 것을 정확히 안다."),
    ("② 아직 모르는 것", "mint", "헷갈리거나 궁금한 것 하나\n(메타인지 훈련!)", "고등학교 유형 가운데 마이스터고가 특성화고와 어떻게 다른지 아직 모르겠다."),
    ("③ 내일 할 것", "gold", "②를 해결할\n작은 행동 하나", "내일 점심시간에 진로 선생님께 여쭤보고, 고입정보포털을 찾아본다."),
]
for r, (a, col, b, ex) in enumerate(guide, 1):
    t.set_cell_shading(r, 0, LIGHT[col])
    cell(t, r, 0, [(a, c_cell_b)], p_c)
    cell(t, r, 1, [[(x, c_cell)] for x in b.split("\n")], p_c)
    cell(t, r, 2, [(ex, c_ex)])
gap()

para(p_l, [("■ 오늘 특강으로 직접 써 봐요", c_h), ("     날짜: 2026년  12월  (      )일", c_cell)])
t = table(3, 2, [22, 98], [16, 16, 16])
for r, (a, col, _, _) in enumerate(guide):
    t.set_cell_shading(r, 0, LIGHT[col])
    cell(t, r, 0, [(a, c_cell_b)], p_c)
gap()

para(p_l, [("■ 한 걸음 더: 한 문단 논술 (선택)", c_h), ("   주제: 나는 왜 공부할까?", c_cell)])
t = table(3, 2, [22, 98], [12, 12, 12])
for r, (a, b) in enumerate([("주장", "나는 ____________________ 라고 생각한다."),
                            ("이유", "왜냐하면 ____________________ 때문이다."),
                            ("예시", "예를 들어 ____________________.")]):
    t.set_cell_shading(r, 0, LIGHT["gray"])
    cell(t, r, 0, [(a, c_cell_b)], p_c)
    cell(t, r, 1, [(b, c_ex)])
gap()
para(p_l, [("✔ 쓰는 요령: ", c_cell_b),
           ("① 책을 덮고 떠올려 쓰기  ② 5분 안에 짧게  ③ 매일 같은 시간(잠들기 전 등)  ④ ②번 줄을 비우지 않기", c_cell)])

# ════════════ 2쪽 ════════════
para(p_c, [("겨울방학 일주일 세 줄 학습일기", c_title)], page_break=True)
para(p_c, [("하루 5분, 일주일만 해 보면 ‘모르는 것’이 보이기 시작합니다", c_sub)])
gap()

t = table(8, 5, [14, 37, 37, 37, 10], [9] + [19] * 7)
for c_, h in enumerate(["날짜", "① 배운 것", "② 아직 모르는 것", "③ 내일 할 것", "확인"]):
    t.set_cell_shading(0, c_, [NAVY, CORAL, MINT, GOLD, NAVY][c_])
    cell(t, 0, c_, [(h, c_cell_h)], p_c)
for r in range(1, 8):
    t.set_cell_shading(r, 0, LIGHT["gray"])
    cell(t, r, 0, [[(f"{r}일째", c_cell_b)], [("  /  ", c_small)]], p_c)
    cell(t, r, 4, [("☐", c_cell)], p_c)
gap()

para(p_l, [("■ 일주일 되돌아보기", c_h)])
t = table(3, 2, [30, 90], [12, 12, 12])
for r, a in enumerate(["가장 많이 자란 것", "아직 남은 것\n(다음 주 목표)", "나에게 한마디\n(‘아직’을 넣어서!)"]):
    t.set_cell_shading(r, 0, LIGHT[["coral", "mint", "gold"][r]])
    cell(t, r, 0, [[(x, c_cell_b)] for x in a.split("\n")], p_c)
gap()

t = table(1, 2, [88, 32], [27])
cell(t, 0, 0, [
    [("‘아직’의 힘", c_cell_b)],
    [("“나는 영어를 못해”가 아니라 “나는 영어를 ", c_cell), ("아직", c_cell_b), (" 못해”.", c_cell)],
    [("실수와 모르는 것은 실패가 아니라 뇌가 자라고 있다는 신호입니다.", c_cell)],
    [("원본 강연이 궁금하면 QR 코드를 찍어 보세요. (TED · 캐롤 드웩, 한국어 자막 선택)", c_small)],
])
qr = qrcode.QRCode(border=1, box_size=8)
qr.add_data("https://www.ted.com/talks/carol_dweck_the_power_of_believing_that_you_can_improve?language=ko")
qr.make(fit=True)
buf = io.BytesIO()
qr.make_image().save(buf, format="PNG")
qcell = t.cell(0, 1)
qcell.set_text("")
qcell.paragraphs[0].para_pr_id_ref = p_c
item = doc.media.add_image(buf.getvalue(), "png")
qcell.paragraphs[0].add_picture(item, width=int(22 * MM), height=int(22 * MM), alignment="CENTER")
para(p_l, [("확인: 담임 선생님 (        )   보호자 (        )", c_small)])

out = "6_세줄학습일기_활동지.hwpx"
doc.save(out)
print("saved", out)
