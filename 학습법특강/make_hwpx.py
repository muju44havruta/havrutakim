"""학습법 특강 강의 원고(소논문형 초안, A4 3장) HWPX 생성 스크립트. 실행: python3 make_hwpx.py
필요 패키지: pip install python-hwpx
"""
from hwpx.document import HwpxDocument

doc = HwpxDocument.new()
MM = 283.465  # 1mm = 283.465 HWPUNIT
doc.page.set_margins(left=int(20 * MM), right=int(20 * MM), top=int(15 * MM), bottom=int(15 * MM),
                     header=int(10 * MM), footer=int(10 * MM))
doc.page.set_page_number(position="BOTTOM_CENTER", prefix="- ", suffix=" -")

FONT = "함초롬바탕"
GOTHIC = "함초롬돋움"
BODY_PT = 10

p_title = doc.styles.ensure_paragraph_format(alignment="CENTER", line_spacing=150)
p_center = doc.styles.ensure_paragraph_format(alignment="CENTER", line_spacing=150)
p_head = doc.styles.ensure_paragraph_format(alignment="LEFT", line_spacing=160)
p_body = doc.styles.ensure_paragraph_format(alignment="JUSTIFY", line_spacing=155,
                                            margins={"intent": int(BODY_PT * 100)})
p_quote = doc.styles.ensure_paragraph_format(alignment="JUSTIFY", line_spacing=155,
                                             margins={"left": int(BODY_PT * 200)})

c_title = doc.styles.ensure_run(bold=True, size=17, font=GOTHIC)
c_sub = doc.styles.ensure_run(size=11, font=GOTHIC, color="#555555")
c_head = doc.styles.ensure_run(bold=True, size=12, font=GOTHIC, color="#1F2A44")
c_body = doc.styles.ensure_run(size=BODY_PT, font=FONT)
c_bold = doc.styles.ensure_run(size=BODY_PT, font=FONT, bold=True)
c_stage = doc.styles.ensure_run(size=BODY_PT, font=GOTHIC, color="#2E7D73")

first = True


def para(pr, parts, foot=None):
    """parts: 문자열 또는 [(텍스트, char_pr)] 리스트"""
    global first
    if isinstance(parts, str):
        parts = [(parts, c_body)]
    if first:  # 새 문서의 빈 첫 문단 재사용
        p = doc.paragraphs[0]
        p.para_pr_id_ref = pr
        first = False
    else:
        p = doc.add_paragraph("", para_pr_id_ref=pr, include_run=False)
    for t, c in parts:
        p.add_run(t, char_pr_id_ref=c)
    if foot:
        p.add_footnote(foot)
    return p


def head(t):
    para(p_head, [("", c_head)])
    para(p_head, [(t, c_head)])


B = lambda t: (t, c_bold)
N = lambda t: (t, c_body)
S = lambda t: (t, c_stage)

c_h2 = doc.styles.ensure_run(bold=True, size=10.5, font=GOTHIC)


def h1(t):
    para(p_head, [("", c_head)])
    para(p_head, [(t, c_head)])


def h2(t):
    para(p_head, [(t, c_h2)])


# ── 제목 ──
para(p_title, [("나의 꿈을 이루기 위해 공부하자", c_title)])
para(p_center, [("― 진로 탐색과 성찰·독서·토론·논술을 잇는 중학생 학습법 ―", c_sub)])
para(p_center, [("원광여자중학교 1학년 학습법 특강 강의 원고(초안) | ○○○ | 2026. 12.", c_sub)])

# ════ Ⅰ. 여는 말 ════
h1("Ⅰ. 여는 말")
h2("1. 특강의 배경")
para(p_body, [N(
    "중학교 1학년은 초등학교와 다른 교과 체제에 적응하면서, 처음으로 ‘무엇을 위해 공부하는가’라는 물음을 "
    "스스로 던지기 시작하는 시기이다. 진로 발달 이론에서도 이 시기는 흥미와 능력에 대한 자기 이해가 형성되는 "
    "성장기에서 구체적인 진로를 탐색하는 탐색기로 넘어가는 전환점으로 본다. 그러나 학교 현장에서 만나는 많은 "
    "학생은 공부를 ‘해야 하는 일’로만 여길 뿐, 자신의 꿈과 오늘의 공부를 연결하지 못한다. 학습 동기가 약한 까닭은 "
    "능력이 부족해서라기보다 공부할 이유와 방법을 아직 찾지 못했기 때문인 경우가 많다.")],
     foot="D. E. Super(1980), “A life-span, life-space approach to career development”, "
          "Journal of Vocational Behavior, 16(3), 282-298.")
para(p_body, [N(
    "교육 제도의 변화도 이 물음을 더 일찍 요구한다. 2022 개정 교육과정에 따라 중학교 자유학기는 한 학기로 "
    "운영되고, 3학년 2학기에는 고등학교 진학을 준비하는 진로연계교육이 도입되었다. 또 2025년부터 고교학점제가 "
    "전면 시행되어 고등학생은 진로에 따라 과목을 선택하여 이수한다. 진로에 대한 최소한의 방향이 없으면 고등학교에서 "
    "과목을 고를 수 없는 구조가 된 것이다. 아울러 겨울방학을 앞둔 1학년 말은 한 해를 돌아보고 2학년을 준비하는 "
    "데 알맞은 시점이다. 이에 본 특강은 1학년 학생들이 자신의 꿈과 공부를 연결하고, 그 꿈을 향해 스스로 실천할 수 "
    "있는 공부 습관을 갖추도록 돕고자 기획하였다.")],
     foot="교육부 고시 제2022-33호(2022 개정 교육과정); 뉴시스, 「2022 개정 교육과정, 중·고등학교 2025년 적용」, "
          "2022.12.22; 뉴시스, 「올해 신입생부터 고교 현장 격변…1등급 4→10%」, 2025.1.2.")
h2("2. 강의 주제와 구성")
para(p_body, [N(
    "강의 주제는 「나의 꿈을 이루기 위해 공부하자」이다. 이 주제에는 두 가지 메시지가 담겨 있다. 하나는 공부의 "
    "출발점이 성적이 아니라 ‘나의 꿈’이어야 한다는 것이고, 다른 하나는 꿈을 이루는 공부에는 방법이 있다는 것이다. "
    "이에 따라 본문은 두 부분으로 구성한다. 파트 1 ‘꿈과 진로’에서는 진로 탐색, 대략적인 목표 설정, 2·3학년의 "
    "단계적 실천, 고등학교 진학의 의미와 고교 유형 선택을 다룬다. 파트 2 ‘꿈을 이루는 공부법’에서는 학습일기를 "
    "통한 반성과 성찰의 습관, 그리고 독서·토론·논술을 하나로 잇는 공부를 제시한다. 강의 첫머리에서는 ‘실패가 "
    "아니라 아직’이라는 성장 마인드셋의 관점을 열어, 학생들이 자신의 가능성을 고정된 것이 아니라 자라는 것으로 "
    "보도록 이끈다.")],
     foot="C. S. Dweck, “The power of believing that you can improve”, TEDxNorrköping, 2014. "
          "https://www.ted.com/talks/carol_dweck_the_power_of_believing_that_you_can_improve?language=ko")

para(p_body, [N(
    "강의는 1학년 120명을 대상으로 체육관 강당에서 45분 동안 진행한다. 대규모 강의가 일방적인 전달에 그치지 "
    "않도록 손 들기 질문과 O/X 퀴즈로 시작하고, 본문 중간에는 짝과 함께 묻고 답하는 짧은 활동을 배치한다. 또한 "
    "‘나의 꿈 카드’와 ‘세 줄 학습일기’로 구성한 활동지를 배부하여, 학생들이 강의 내용을 그 자리에서 자기 언어로 "
    "적어 보게 한다. 강의에서 들은 내용을 직접 말하고 써 보는 경험 자체가 본 특강이 강조하는 성찰과 표현의 첫 "
    "실천이 되도록 한 것이다.")])

# ════ Ⅱ. 본문 ════
h1("Ⅱ. 본문")
h2("1. 파트 1 ― 꿈과 진로: 왜 공부하는가")
para(p_body, [B("가. 진로 탐색: 꿈을 동사로 생각하기. "), N(
    "학생들은 흔히 꿈을 의사, 교사와 같은 직업 이름, 즉 명사로 말한다. 그러나 직업은 사회 변화에 따라 사라지거나 "
    "새로 생기므로, ‘무엇을 하며 살고 싶은가’라는 동사로 꿈을 생각할 때 진로의 선택지가 넓어진다. ‘아픈 사람을 돕는 "
    "일’이라는 꿈은 의사뿐 아니라 간호사, 약사, 의료기기 개발자, 상담가로도 이어진다. 진로 탐색은 좋아하는 것, "
    "잘하는 것, 세상에 필요한 것이라는 세 영역이 겹치는 지점을 찾는 과정이며, 커리어넷의 진로심리검사와 직업 정보, "
    "직업인 인터뷰 영상은 이 탐색을 돕는 공적 도구이다.")])
para(p_body, [B("나. 대략적인 목표 설정과 단계적 실천. "), N(
    "목표 설정 이론에 따르면 구체적이고 도전적인 목표는 노력의 방향을 정하고 지속성을 높인다. 다만 중학교 1학년에게 "
    "필요한 것은 확정된 정답이 아니라 방향을 알려 주는 나침반으로서의 ‘대략적인 목표’이다. 목표가 바뀌는 것은 "
    "실패가 아니라 탐색의 자연스러운 결과이다. 이 목표를 학년별 실천으로 나누면, 1학년은 자기 이해와 탐색의 시기, "
    "2학년은 국어·영어·수학의 기초와 독서 습관을 다지는 ‘기초 체력’의 시기, 3학년은 진로연계교육과 함께 고교 "
    "선택을 준비하는 시기로 설정할 수 있다.")],
     foot="E. A. Locke & G. P. Latham(2002), “Building a practically useful theory of goal setting and task "
          "motivation”, American Psychologist, 57(9), 705-717.")
para(p_body, [B("다. 고등학교 진학의 의미와 고교 선택. "), N(
    "고교학점제 체제에서 고등학교는 졸업장을 얻는 곳이 아니라 꿈으로 가는 길을 스스로 고르는 곳이다. 고등학교는 "
    "일반고, 특수목적고, 특성화고·마이스터고, 자율고로 나뉘며, 어느 유형이 더 우월한 것이 아니라 학생에게 맞는 "
    "유형이 있을 뿐이다. ‘일반계고냐 직업계고냐’의 선택 역시 성적이 아니라 하고 싶은 일, 이론·탐구형인지 "
    "실습·현장형인지와 같은 배움의 방식, 적성과 흥미라는 세 기준으로 판단하도록 안내한다. 한편 현재 고교 내신은 "
    "5등급제로 바뀌었고 대입 제도는 앞으로도 달라질 수 있으나, 자신이 무엇을 배우고 싶은지 아는 학생이 유리하다는 "
    "점은 변하지 않는다.")],
     foot="교육부, 「미래 사회를 대비하는 2028 대학입시제도 개편 확정안」, 2023.12.27. "
          "https://www.korea.kr/briefing/policyBriefingView.do?newsId=156607888 ; 교육부 고입정보포털 "
          "https://www.hischool.go.kr")

h2("2. 파트 2 ― 꿈을 이루는 공부법: 어떻게 공부하는가")
para(p_body, [B("가. 메타인지와 학습일기: 반성과 성찰의 습관. "), N(
    "꿈을 향한 공부의 첫째 조건은 자기 학습을 스스로 점검하는 힘이다. 메타인지란 자신이 무엇을 알고 무엇을 모르는지 "
    "인식하고 조절하는 능력으로, 자기조절학습의 핵심 요소이다. EBS 다큐멘터리 「0.1%의 비밀」은 전국 모의고사 상위 "
    "0.1% 학생들이 자신의 기억량을 정확히 예측한다는 점에서 일반 학생과 달랐음을 보여 주었다. 메타인지를 기르는 "
    "실천 방법으로 본 특강은 학습일기를 제안한다. 하버드경영대학원 연구진의 실험에서 하루 15분씩 배운 내용을 글로 "
    "정리하며 성찰한 집단은 최종 평가에서 대조 집단보다 22.8% 높은 성과를 보였다. 성인을 대상으로 한 연구이지만, "
    "되돌아보는 시간이 학습 시간 못지않게 중요하다는 점을 시사한다.")],
     foot="J. H. Flavell(1979), “Metacognition and cognitive monitoring”, American Psychologist, 34(10), 906-911; "
          "B. J. Zimmerman(2002), “Becoming a self-regulated learner: An overview”, Theory Into Practice, 41(2), "
          "64-70; EBS 다큐프라임 〈학교란 무엇인가〉 8부 「0.1%의 비밀」, 2010.11.29 방송.")
para(p_body, [N(
    "학습일기는 학생이 매일 실천할 수 있도록 세 줄로 단순화한다. 첫 줄에는 오늘 배운 것을 자기 말로, 둘째 줄에는 "
    "아직 모르는 것을, 셋째 줄에는 이를 해결할 다음 날의 행동을 적는다. 둘째 줄이 메타인지를 직접 훈련하는 부분이다. "
    "또한 교과서를 덮고 빈 종이에 배운 내용을 떠올려 쓰게 하면, 다시 읽기보다 장기 기억에 효과적인 ‘인출 연습’의 "
    "효과까지 얻을 수 있다.")],
     foot="G. Di Stefano, F. Gino, G. P. Pisano & B. R. Staats(2014), “Making Experience Count: The Role of "
          "Reflection in Individual Learning”, HBS Working Paper 14-093; H. L. Roediger & J. D. Karpicke(2006), "
          "“Test-Enhanced Learning”, Psychological Science, 17(3), 249-255.")
para(p_body, [B("나. 독서·토론·논술의 연계: 읽고, 나누고, 쓰기. "), N(
    "둘째 공부법은 독서와 토론과 논술을 하나의 흐름으로 잇는 것이다. 독서는 타인의 생각을 받아들이는 과정이고, "
    "토론은 그 생각을 다른 사람과 나누며 검증하는 과정이며, 논술은 그것을 자기 언어로 재구성하여 내면화하는 "
    "과정이다. 토론의 방법으로는 짝을 지어 질문하고 대답하는 하브루타를 제안한다. ‘왜 그럴까’, ‘정말 그럴까’, "
    "‘다른 생각은 없을까’와 같은 질문은 읽은 내용을 비판적으로 검토하게 한다. 논술은 주장·이유·예시의 세 문장으로 "
    "이루어진 한 문단 쓰기에서 출발하여 학습일기와 결합한다. 과학·사회·수학 교과에서 글쓰기 활동이 학습 성취를 "
    "높인다는 메타분석 결과, 그리고 되돌아보기를 포함한 글쓰기에서 효과가 더 컸다는 선행 연구는 학습일기와 논술을 "
    "잇는 이 방법의 근거가 된다.")],
     foot="전성수(2012), 『부모라면 유대인처럼 하브루타로 교육하라』, 예담프렌드; S. Graham, S. A. Kiuhara & "
          "M. MacKay(2020), Review of Educational Research, 90(2), 179-226; R. L. Bangert-Drowns, M. M. Hurley & "
          "B. Wilkinson(2004), Review of Educational Research, 74(1), 29-58.")

# ════ Ⅲ. 맺음말 ════
h1("Ⅲ. 맺음말")
para(p_body, [N(
    "본 특강은 ‘왜 공부하는가’와 ‘어떻게 공부하는가’라는 두 물음에 차례로 답하고자 하였다. 파트 1에서는 꿈을 "
    "동사로 생각하는 진로 탐색, 나침반으로서의 대략적인 목표, 학년별 단계적 실천, 그리고 고교학점제 시대에 "
    "고등학교를 스스로 선택하는 기준을 제시하였다. 파트 2에서는 메타인지를 기르는 세 줄 학습일기와 인출 연습, "
    "그리고 독서·토론·논술을 잇는 공부를 제안하였다.")])
para(p_body, [N(
    "두 부분을 관통하는 메시지는 하나이다. "), B("공부는 꿈으로 가는 길이고, 그 길은 매일의 작은 성찰과 표현으로 "
                                         "만들어진다. "), N(
    "꿈은 바뀔 수 있지만 오늘 쓴 세 줄의 학습일기, 오늘 읽은 한 쪽, 친구와 나눈 질문 하나는 사라지지 않고 쌓여 "
    "자기 주도적으로 배우는 힘이 된다. 따라서 특강 이후에는 ‘나의 꿈 카드’ 작성과 겨울방학 학습일기 실천이 "
    "이어지도록 학급 담임과 가정의 관심이 함께할 필요가 있다. 학생들이 자신의 부족함을 ‘실패’가 아니라 ‘아직’으로 "
    "받아들이고, 꿈 → 목표 → 오늘의 세 줄로 이어지는 공부를 시작하기를 기대한다.")])

out = "3_학습법특강_강의원고.hwpx"
doc.save(out)
print("saved", out)
print("본문 글자 수(공백 포함):", sum(len(p.text) for p in doc.paragraphs))
