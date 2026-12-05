"""학습법 특강 강의 원고(줄글, A4 3장) HWPX 생성 스크립트. 실행: python3 make_hwpx.py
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

# ── 표지 정보 ──
para(p_title, [("나의 꿈을 이루기 위해 공부하자", c_title)])
para(p_center, [("― 진로를 찾고, 되돌아보고, 읽고·나누고·쓰는 공부법 ―", c_sub)])
para(p_center, [("원광여자중학교 1학년 학습법 특강 강의 원고 | 대상: 1학년 120명 | 장소: 체육관 강당 | "
                 "시간: 45분 | 강사: ○○○", c_sub)])

# ── 1. 여는 말 ──
head("1. 여는 말: 손을 들어 볼까요 (아이스브레이킹 3분)")
para(p_body, [S("[인사 후 질문] "), N(
    "안녕하세요, 원광여자중학교 1학년 여러분. 강의를 시작하기 전에 질문 하나 하겠습니다. 오늘 아침에 "
    "‘아, 공부하기 싫다.’라고 생각한 사람은 손을 들어 보세요. 생각보다 많네요. 정직해서 아주 좋습니다. "
    "그러면 이번에는 ‘하고 싶은 일이 하나라도 있는 사람’ 손을 들어 보세요. 이번에도 많은 손이 올라왔습니다. "
    "마지막으로 ‘그 일을 하기 위해 지금 무엇을 해야 하는지 알고 있는 사람’은 손을 들어 볼까요? 손이 확 줄었지요. "
    "바로 그 빈자리, 하고 싶은 일과 오늘 해야 할 일 사이의 빈칸을 채우는 것이 오늘 45분 동안 우리가 함께할 일입니다.")])
para(p_body, [S("[O/X 퀴즈] "), N(
    "몸풀기로 공부 상식 퀴즈를 내 보겠습니다. 맞으면 두 팔로 동그라미, 틀리면 엑스를 만들어 주세요. "
    "첫째, 머리가 좋은 사람이 공부를 잘한다. 둘째, 교과서를 세 번 읽는 것이 최고의 복습이다. 셋째, 꿈은 한 번 "
    "정하면 바꾸면 안 된다. 세 문제 모두 정답은 엑스입니다. 왜 엑스인지는 오늘 강의를 들으며 하나씩 확인하게 될 것입니다.")])

# ── 2. 여는 영상 ──
head("2. 여는 영상: 실패가 아니라 ‘아직’ (3분)")
para(p_body, [S("[영상 시청] "), N(
    "미국 스탠퍼드대학교의 심리학자 캐롤 드웩 교수의 강연 앞부분을 함께 보겠습니다. 어떤 학교에서는 과목을 "
    "통과하지 못한 학생에게 ‘낙제’ 대신 ‘아직(Not Yet)’이라는 성적을 준다고 합니다. ‘나는 수학을 못해.’와 "
    "‘나는 수학을 아직 못해.’는 한 단어 차이지만, 앞의 말은 문을 닫고 뒤의 말은 문을 열어 둡니다. 드웩 교수는 "
    "능력이 타고나는 것이 아니라 노력과 좋은 전략으로 자란다고 믿는 마음을 ‘성장 마인드셋’이라고 불렀습니다. "
    "오늘부터 여러분 마음속 성적표에는 ‘실패’ 대신 ‘아직’이라고 써 주세요.")],
     foot="Carol S. Dweck, “The power of believing that you can improve”, TEDxNorrköping, 2014. "
          "https://www.ted.com/talks/carol_dweck_the_power_of_believing_that_you_can_improve?language=ko")

# ── 3. Part 1 ──
head("3. 꿈과 진로: 왜 공부하는지, 나에게서 답을 찾기 (17분)")
para(p_body, [B("꿈은 명사가 아니라 동사입니다. "), N(
    "‘장래 희망이 뭐예요?’라고 물으면 우리는 보통 의사, 교사, 디자이너처럼 직업 이름을 말합니다. 그런데 직업은 "
    "시대에 따라 사라지기도 하고 새로 생기기도 합니다. 그래서 저는 직업 이름보다 ‘무엇을 하며 살고 싶은가’를 "
    "먼저 생각해 보자고 권합니다. ‘의사’ 대신 ‘아픈 사람을 돕는 일’이라고 말하면 간호사, 약사, 의료기기 개발자, "
    "상담가처럼 길이 여러 갈래로 보이기 시작합니다. 옆 친구에게 30초 동안 ‘나는 ○○하는 사람이 되고 싶다.’를 "
    "말해 봅시다.")])
para(p_body, [B("진로 탐구는 세 개의 원에서 시작합니다. "), N(
    "첫째 원은 시간 가는 줄 모르고 하는 ‘좋아하는 것’, 둘째 원은 남보다 쉽게 되거나 칭찬을 받는 ‘잘하는 것’, "
    "셋째 원은 누군가에게 도움이 되는 ‘세상에 필요한 것’입니다. 세 원이 겹치는 곳에 여러분의 진로가 있습니다. "
    "혼자 찾기 어렵다면 커리어넷의 진로심리검사와 직업인 인터뷰 영상, 고용24의 직업 정보를 활용해 보세요. "
    "이번 겨울방학에 진로심리검사 한 번, 관심 직업 영상 한 편이면 충분한 출발입니다.")])
para(p_body, [B("목표는 정답이 아니라 나침반입니다. "), N(
    "중학교 1학년이 지금 정하는 꿈은 ‘대략’이면 충분하고, 바뀌어도 괜찮습니다. 중요한 것은 방향입니다. "
    "방향이 생기면 오늘 공부할 이유가 생기고, 공부할 이유가 생기면 같은 한 시간도 다르게 쓰게 됩니다. "
    "앞으로의 계획은 이렇게 세워 봅시다. 1학년인 지금은 나를 탐색하는 시기입니다. 2학년은 국어·영어·수학의 "
    "기초와 독서 습관을 다지는 ‘기초 체력의 해’입니다. 3학년은 고등학교를 선택하고 준비하는 해로, 2학기에는 "
    "고등학교에서 배울 내용을 미리 알아보는 진로연계교육 시간도 있습니다.")],
     foot="2022 개정 교육과정에 따라 중학교 자유학기는 한 학기로 운영되고, 3학년 2학기에 진로연계교육이 도입되었다. "
          "뉴시스, 「2022 개정 교육과정, 중·고등학교 2025년 적용」, 2022.12.22.")
para(p_body, [B("고등학교에는 왜 갈까요? "), N(
    "고등학교는 그냥 졸업장을 받으러 가는 곳이 아니라 꿈으로 가는 길을 ‘고르는’ 곳입니다. 2025년부터 "
    "고교학점제가 전면 시행되어 고등학생은 자신의 진로에 따라 들을 과목을 직접 선택합니다. 그런데 진로가 없으면 "
    "과목도 고를 수 없습니다. 중학교에서 진로를 탐색하는 일이 곧 고등학교 공부를 준비하는 일인 이유가 여기에 "
    "있습니다. 참고로 지금 고등학교 내신은 5등급제로 바뀌었고, 여러분이 대학에 가는 2032학년도까지 입시 제도는 "
    "또 달라질 수 있습니다. 제도는 바뀌어도 ‘내가 무엇을 배우고 싶은지 아는 사람’이 유리하다는 사실은 바뀌지 "
    "않습니다.")],
     foot="교육부, 「미래 사회를 대비하는 2028 대학입시제도 개편 확정안」, 2023.12.27. "
          "https://www.korea.kr/briefing/policyBriefingView.do?newsId=156607888")
para(p_body, [B("일반고일까요, 직업계고일까요? "), N(
    "고등학교는 다양한 과목을 폭넓게 배우는 일반고, 과학·외국어·예술·체육처럼 한 분야에 집중하는 특수목적고, "
    "직업 분야의 전문 기술을 배우는 특성화고와 마이스터고, 학교가 교육과정을 자율적으로 운영하는 자율고로 "
    "나뉩니다. 이 가운데 더 좋은 학교는 없고 나에게 맞는 학교가 있을 뿐입니다. 직업계고에서도 졸업 후 취업과 "
    "진학을 모두 할 수 있습니다. 학교를 고를 때는 세 가지를 기준으로 삼으세요. 내 꿈으로 가는 가장 좋은 길은 "
    "무엇인가, 나는 이론과 탐구가 맞는가 아니면 실습과 현장이 맞는가, 검사 결과와 부모님·선생님의 의견은 "
    "어떠한가. 성적이 아니라 ‘나’를 기준으로 고르는 것이 가장 후회 없는 선택입니다.")],
     foot="고등학교 유형별 입학 전형은 교육부 고입정보포털(https://www.hischool.go.kr), 특성화고·마이스터고 정보는 "
          "하이파이브(HIFIVE) 포털에서 확인할 수 있다.")

# ── 4. Part 2 ──
head("4. 꿈을 이루는 공부법: 되돌아보고, 읽고, 나누고, 쓰기 (18분)")
para(p_body, [B("공부 잘하는 사람은 ‘모르는 것’을 압니다. "), N(
    "처음에 낸 퀴즈의 첫 번째 정답을 확인해 볼까요. EBS 다큐멘터리 〈학교란 무엇인가〉의 「0.1%의 비밀」 편에서 "
    "전국 모의고사 상위 0.1% 학생들과 보통 학생들에게 단어를 외우게 한 뒤 몇 개를 기억할지 미리 예측하게 했습니다. "
    "상위권 학생들은 예측한 개수와 실제로 쓴 개수가 거의 같았습니다. 차이는 지능이 아니라, 내가 무엇을 알고 무엇을 "
    "모르는지 정확히 아는 힘, 곧 ‘메타인지’였습니다.")],
     foot="EBS 다큐프라임 〈학교란 무엇인가〉 8부 「0.1%의 비밀」, 2010.11.29 방송. 메타인지 개념은 "
          "J. H. Flavell(1979), “Metacognition and cognitive monitoring”, American Psychologist, 34(10)에서 비롯되었다.")
para(p_body, [B("메타인지를 기르는 가장 쉬운 방법은 학습일기입니다. "), N(
    "하버드경영대학원 연구진은 같은 훈련을 받는 사람들 가운데 한 집단에게 하루 15분씩 그날 배운 것을 글로 "
    "정리하며 되돌아보게 했습니다. 그 결과 이 집단은 마지막 시험에서 그렇지 않은 집단보다 약 23% 높은 점수를 "
    "받았습니다. 어른을 대상으로 한 연구이지만, 되돌아보는 15분이 공부를 더 하는 15분보다 힘이 셀 수 있다는 것을 "
    "보여 줍니다. 그래서 오늘 밤부터 세 줄짜리 학습일기를 써 보기를 권합니다. ")
    , B("첫째 줄에는 오늘 배운 것 하나를 내 말로, 둘째 줄에는 아직 모르는 것 하나를, 셋째 줄에는 그것을 해결할 "
        "내일의 작은 행동 하나를 씁니다. "), N("특히 둘째 줄, ‘아직 모르는 것’을 쓰는 순간이 바로 메타인지를 "
                                          "훈련하는 순간입니다.")],
     foot="G. Di Stefano, F. Gino, G. P. Pisano & B. R. Staats, “Making Experience Count: The Role of Reflection "
          "in Individual Learning”, Harvard Business School Working Paper 14-093, 2014(성찰 집단 22.8% 향상).")
para(p_body, [B("읽기 세 번보다 떠올리기 한 번이 오래 갑니다. "), N(
    "퀴즈 두 번째 문제의 답이 여기에 있습니다. 심리학 연구에 따르면 같은 내용을 여러 번 다시 읽은 학생보다, "
    "책을 덮고 스스로 떠올려 본 학생이 일주일 뒤에 훨씬 많이 기억했습니다. 이것을 ‘인출 연습’이라고 합니다. "
    "학습일기를 쓸 때 교과서를 덮고 빈 종이에 오늘 배운 것을 떠올려 써 보세요. 떠오르지 않는 부분이 바로 내가 "
    "모르는 부분입니다. 지금 옆 친구에게 오늘 강의에서 기억나는 것 하나를 30초 동안 설명해 봅시다.")],
     foot="H. L. Roediger & J. D. Karpicke(2006), “Test-Enhanced Learning: Taking Memory Tests Improves Long-Term "
          "Retention”, Psychological Science, 17(3), 249-255.")
para(p_body, [B("읽고, 나누고, 쓰는 사람이 생각하는 사람이 됩니다. "), N(
    "두 번째 공부법은 독서와 토론과 논술을 하나로 잇는 것입니다. 책을 읽는 것은 남의 생각을 빌려 오는 일이고, "
    "토론은 그 생각을 친구와 나누며 부딪혀 보는 일이며, 논술은 그 생각을 내 글로 만들어 진짜 내 것으로 삼는 "
    "일입니다. 하루 20분 책을 읽고, 읽은 내용으로 질문 하나를 만들어 친구와 묻고 답해 보세요. 짝을 지어 질문하고 "
    "대답하며 공부하는 이 방법을 ‘하브루타’라고 합니다. ‘왜 그럴까?’, ‘정말 그럴까?’, ‘다른 생각은 없을까?’ 이 세 "
    "질문만으로도 대화는 깊어집니다. 지금 짝과 1분 동안 ‘나는 왜 공부할까?’를 묻고 답해 봅시다.")])
para(p_body, [B("한 문단 논술은 세 문장이면 충분합니다. "), N(
    "첫 문장은 ‘나는 ○○라고 생각한다.’라는 주장, 둘째 문장은 ‘왜냐하면 ○○ 때문이다.’라는 이유, 셋째 문장은 "
    "‘예를 들어 ○○.’라는 예시입니다. 책을 읽은 날에는 학습일기 아래에 이 한 문단을 덧붙여 보세요. 과학·사회·"
    "수학 수업에서 글쓰기 활동이 학습 성취를 높인다는 연구 결과처럼, 쓰는 사람은 결국 더 깊이 이해하는 사람이 "
    "됩니다. 쓸 줄 알아야 진짜 아는 것입니다.")],
     foot="S. Graham, S. A. Kiuhara & M. MacKay(2020), “The Effects of Writing on Learning in Science, Social Studies, "
          "and Mathematics: A Meta-Analysis”, Review of Educational Research, 90(2), 179-226(평균 효과크기 g=0.30).")

# ── 5. 마무리 ──
head("5. 맺는 말: 꿈, 목표, 그리고 오늘의 세 줄 (4분)")
para(p_body, [S("[활동] "), N(
    "나누어 준 활동지의 ‘나의 꿈 카드’를 꺼내 주세요. 첫 칸에는 ‘나는 ○○하는 사람이 되고 싶다.’를, 둘째 칸에는 "
    "2학년 때 다질 기초 하나를, 셋째 칸에는 이번 겨울방학 약속을 적습니다. 약속은 크지 않아도 됩니다. ‘하루 세 줄 "
    "학습일기와 책 한 권’이면 충분합니다. 다 쓴 사람 가운데 세 명만 일어나서 큰 소리로 읽어 볼까요? 큰 박수로 "
    "응원해 줍시다.")])
para(p_body, [N(
    "처음에 낸 퀴즈의 마지막 문제를 기억하나요? 꿈은 한 번 정하면 바꾸면 안 된다는 말은 틀렸습니다. 꿈은 바뀌어도 "
    "괜찮습니다. 다만 꿈이 바뀌어도 오늘 쓴 세 줄, 오늘 읽은 한 쪽, 친구와 나눈 질문 하나는 사라지지 않고 여러분 "
    "안에 쌓입니다. 꿈은 내일 이루는 것이 아니라 오늘 한 줄을 쓰는 데서 시작됩니다. ")
    , B("꿈, 목표, 그리고 오늘의 세 줄. "), N("여러분은 실패한 것이 아니라 ‘아직’ 가는 중입니다. 오늘 함께해 주어 "
                                         "고맙습니다.")])

out = "3_학습법특강_강의원고.hwpx"
doc.save(out)
print("saved", out)
print("본문 글자 수(공백 포함):", sum(len(p.text) for p in doc.paragraphs))
