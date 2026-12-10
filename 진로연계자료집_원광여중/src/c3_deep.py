# -*- coding: utf-8 -*-
# Ⅲ. 고등학교 톺아보기
divider(3, 'Ⅲ', '고등학교 톺아보기',
 '‘톺아보다’는 <b>샅샅이 더듬어 뒤지면서 살피다</b>라는 뜻이에요.<br>고등학교에서는 무엇을, 어떻게 배우고, 어떻게 평가받을까요? '
 '2022 개정 교육과정과 고교학점제, 달라진 내신과 수능까지 <span class="hl">고등학교 3년의 모습</span>을 꼼꼼히 들여다봅시다.',
 [('2022 개정 교육과정 이해', 'iii_cur'), ('고등학교 생활 Tip · 하루 일과', 'iii_day'), ('일반고 톺아보기', 'iii_gen'),
  ('고등학교 공부 Tip', 'iii_study'), ('특수목적고 톺아보기', 'iii_sp'), ('고등학교 성적 관리 Tip', 'iii_grade'),
  ('직업계고 톺아보기', 'iii_voc'), ('대학수학능력시험 Tip', 'iii_csat')], 'p3')

# ---------- 1. 2022 개정 교육과정 ----------
quad = [('개별성 · 다양성', '#5468E8', '학생 <b>개별 성장과 진로 연계</b> 교육 지원<br>삶과 연계한 <b>역량 함양</b> 교육과정 개선'),
        ('분권화 · 자율화', '#14B39A', '지역 분권화와 <b>학교·교사 자율성</b>에 기반한 교육과정 강화<br>국민과 함께하는 교육과정 개발'),
        ('공공성 · 책무성', '#F2A24C', '<b>기초학력</b>과 배려 대상(특수교육, 다문화 등) 교육 체계화<br>지속 가능한 미래와 <b>불확실성에 대비</b>한 교육 강화'),
        ('디지털 기반 교육', '#0E9474', '온·오프라인 연계 등 <b>미래지향적 수업·평가</b> 재설계<br>디지털 기반 삶·학습과 연계한 공간 재구조화')]
qh = ''.join('<div style="border:2px solid %s;border-radius:4mm;padding:2.6mm 3.5mm;background:#fff"><div style="background:%s;color:#fff;border-radius:10mm;text-align:center;font-family:Jua;font-size:12pt;padding:.4mm 0;margin-bottom:1.6mm">%s</div><div class="small">%s</div></div>' % (c, c, a, b) for a, c, b in quad)
P(3, sec('1', '2022 개정 교육과정 이해', '2025학년도 고등학교 1학년부터 2022 개정 교육과정과 고교학점제가 함께 적용되고 있어요.') +
  '<div class="sub">가. 주요 방향</div>'
  '<div style="position:relative"><div class="grid g2" style="gap:12mm 4mm">' + qh + '</div>'
  '<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:#2A2340;color:#fff;font-family:Jua;font-size:14pt;padding:2.4mm 6mm;border-radius:4mm;box-shadow:0 0 0 2.5mm #FFFDF8">미래 인재 양성</div></div>'
  '<div class="sub">나. 과목 구조와 편제</div>'
  '<div class="grid" style="grid-template-columns:1fr 2.1fr;gap:4mm">'
  '<div class="card" style="background:#EEEBFF;border:0;text-align:center"><span class="pill solid">1학년 중심</span><div style="font-family:Jua;font-size:17pt;color:#5443B0;margin:1.5mm 0">공통과목</div><div class="small">기초 소양과 기본 학력을 기르고, 학문의 기본을 이해하는 과목 <span class="muted">(학생 수준에 따른 대체 이수 과목 포함)</span></div></div>'
  '<div class="card" style="text-align:center"><span class="pill solid">2·3학년 중심</span><div style="font-family:Jua;font-size:17pt;color:#5443B0;margin:1.5mm 0">선택과목</div><div class="grid g3" style="gap:2mm">'
  '<div style="background:#F3E8FF;border-radius:3mm;padding:2mm"><b>일반 선택</b><div class="tiny">교과별 학문의 주요 내용 이해와 탐구</div></div>'
  '<div style="background:#E4F7E9;border-radius:3mm;padding:2mm"><b>진로 선택</b><div class="tiny">교과별 심화 학습, 진로 관련 과목</div></div>'
  '<div style="background:#E1F3FC;border-radius:3mm;padding:2mm"><b>융합 선택</b><div class="tiny">교과 내·교과 간 주제 융합, 실생활 체험·응용</div></div></div></div></div>'
  '<div class="box tint mt2" style="display:flex;align-items:center;gap:5mm"><div style="font-family:Jua;font-size:26pt;color:#5443B0;flex:none">192<span style="font-size:13pt">학점</span></div>'
  '<div class="small">고등학교 3년 동안 이수할 총 학점은 <b>192학점</b>이에요. <b>교과(군) 174학점 + 창의적 체험활동 18학점(288시간)</b>으로 편성돼요.</div></div>'
  '<table class="t small mt2"><tr><th style="width:26%">학교 유형</th><th>교과(군) 174학점 가운데 필수 이수 학점</th></tr>'
  '<tr><td class="h">일반고</td><td>필수 이수 학점 <b>84학점</b></td></tr>'
  '<tr><td class="h">특수목적고<br><span class="tiny">(산업수요 맞춤형고 제외)</span></td><td>필수 이수 학점 <b>75학점</b> · 자율 이수 학점 중 <b>68학점 이상</b>을 특목고 전공 관련 선택과목으로 편성</td></tr>'
  '<tr><td class="h">특성화고<br><span class="tiny">(산업수요 맞춤형고 포함)</span></td><td>보통 교과 필수 이수 <b>64학점</b>, 전문 교과 필수 이수 <b>80학점</b> · 현장 실습을 교육과정에 포함해 운영</td></tr></table>' +
  src('<b>자료</b> : 교육부(2022), 「초·중등학교 교육과정 총론」(교육부 고시 제2022-33호) · 교육부 2022 개정 교육과정 추진 방향 재구성'), pid='iii_cur')

grade5 = [('1등급', '10%', '10%'), ('2등급', '24%', '34%'), ('3등급', '32%', '66%'), ('4등급', '24%', '90%'), ('5등급', '10%', '100%')]
g5 = ''.join('<div style="flex:%s;background:%s;color:#fff;text-align:center;padding:1.6mm 0;line-height:1.2"><div style="font-family:Jua;font-size:12pt">%s</div><div class="tiny">%s <span style="opacity:.8">(누적 %s)</span></div></div>' % (max(int(b[:-1]),16), c, a, b, cu)
             for (a, b, cu), c in zip(grade5, ['#5443B0', '#7A68D9', '#9A8CE6', '#B6ACEE', '#CFC8F4']))
bell = ('<svg viewBox="0 0 80 34" width="100%"><path d="M2 30 C20 30,26 3,40 3 C54 3,60 30,78 30" fill="#FFE7B8" stroke="#EE9A2E" stroke-width="1.2"/>'
        + ''.join('<line x1="%d" y1="6" x2="%d" y2="30" stroke="#fff" stroke-width=".6" stroke-dasharray="1 1"/>' % (x, x) for x in (12, 20, 28, 36, 44, 52, 60, 68)) +
        '<text x="40" y="33.6" text-anchor="middle" font-size="3.2" fill="#555">비교 집단 안에서 순서대로 줄 세우기</text></svg>')
stair = ('<svg viewBox="0 0 80 34" width="100%">' + ''.join('<rect x="%d" y="%d" width="13" height="%d" rx="1.2" fill="%s"/><text x="%.1f" y="%d" text-anchor="middle" font-size="4.4" font-family="Jua" fill="#fff">%s</text>' % (6 + i * 14, 28 - (5 - i) * 5, (5 - i) * 5 + 2, c, 12.5 + i * 14, 28 - (5 - i) * 5 + 5, l)
         for i, (l, c) in enumerate(zip('ABCDE', ['#C97B12', '#E08E1F', '#EE9A2E', '#F4B05E', '#F7C887']))) +
         '<text x="40" y="33.6" text-anchor="middle" font-size="3.2" fill="#555">성취기준에 도달한 정도로 평가하기</text></svg>')
P(3, '<div class="kicker">1. 2022 개정 교육과정 이해</div>' + sub('다. 고교 내신 변화와 성취평가제') +
  '<div class="box line"><h4>① 내신 석차등급(상대평가)이 9등급제 → <span style="color:#E0403F">5등급제</span>로 바뀌었어요</h4>'
  '<div style="display:flex;border-radius:2.5mm;overflow:hidden;margin-top:1.5mm">' + g5 + '</div>'
  '<p class="tiny muted mt1">※ 체육·예술·교양 교과(군), 과학탐구실험 과목은 성취도(절대평가)만 기재해요.</p></div>'
  '<div class="box line mt2"><h4>② 사회·과학 교과의 융합선택 9과목은 석차등급을 내지 않아요</h4><p class="small">대입 안정성을 지키면서도 고교학점제의 과목 선택권을 보장하고, 실생활과 연계한 탐구·문제 해결 중심 수업을 돕기 위해서예요.</p>'
  '<p class="tiny muted mt1">여행지리, 역사로 탐구하는 현대 세계, 사회문제 탐구, 금융과 경제생활, 윤리문제 탐구, 기후변화와 지속가능한 세계, 과학의 역사와 문화, 기후변화와 환경생태, 융합과학 탐구</p></div>'
  '<div class="grid g2 mt2"><div class="box line"><h4>③ 모든 과목의 성취도가 대학에 제공돼요</h4><p class="small">학교생활기록부의 과목별 성적 정보를 대학에 제공하는 방식이 바뀌었어요.</p></div>'
  '<div class="box line"><h4>④ 서·논술형 평가가 늘어나요</h4><p class="small">사고력과 문제 해결력을 키우는 평가 혁신을 위해 확대돼요.</p></div></div>'
  '<div class="sub">성취평가제는 무엇인가요?</div>'
  '<p class="small">국가 교육과정에 근거한 교과목별 <b>성취기준에 도달한 정도</b>로 학생의 성취수준을 평가하는 제도예요. ‘누가 더 잘했는지’가 아니라 <span class="hl">‘무엇을 어느 정도 성취했는지’</span>를 평가해요.</p>'
  '<div class="grid g2 mt1"><div class="card center" style="padding:2.5mm"><span class="pill" style="background:#FFF1DC;color:#B86E10">석차 등급제 (상대평가)</span>' + bell + '</div>'
  '<div class="card center" style="padding:2.5mm"><span class="pill" style="background:#FFF1DC;color:#B86E10">성취평가제 (절대평가)</span>' + stair + '</div></div>'
  '<div class="qrrow mt1" style="justify-content:flex-end;gap:6mm;align-items:center"><span class="small">고교 교육과정과 내신 개편안, 과목별 평가 방식을 더 알고 싶다면 ▶</span>' +
  qr('https://m.site.naver.com/1Bo3D', '고교 교육과정', 14) + qr('https://m.site.naver.com/1BHAp', '내신 개편 · 성취평가제', 14) + '</div>' +
  src('<b>자료</b> : 교육부(2023. 12. 27.), 「2028 대학입시제도 개편 확정안」 · 한국교육과정평가원(2023), 「성취평가제 이해와 실제」 재구성'))

tbl5 = '<table class="t c small mt1"><tr><th>등급</th>' + ''.join('<th>%d등급</th>' % i for i in range(1, 6)) + '</tr><tr><td class="h">비율</td>' + ''.join('<td style="height:11mm">%s</td>' % x for x in ['(&nbsp;&nbsp;&nbsp;&nbsp;)%', '(&nbsp;&nbsp;&nbsp;&nbsp;)%<br><span class="tiny">누적 34%</span>', '(&nbsp;&nbsp;&nbsp;&nbsp;)%<br><span class="tiny">누적 66%</span>', '(&nbsp;&nbsp;&nbsp;&nbsp;)%<br><span class="tiny">누적 90%</span>', '10%<br><span class="tiny">누적 100%</span>']) + '</tr></table>'
P(3, ws('2022 개정 교육과정 톺아보기',
  q(1, '2022 개정 교육과정의 주요 방향 네 가지를 써 보세요.') + '<div class="grid g4 mt1" style="gap:2mm">' + ''.join('<div class="wbox" style="height:15mm"></div>' for _ in range(4)) + '</div>' +
  q(2, '2022 개정 교육과정의 고교 과목 구조를 정리해 보세요.') + wbox(26, '<div class="small"><b>1학년</b> :</div><div class="small" style="margin-top:7mm"><b>2·3학년</b> :</div>') +
  q(3, '고교 내신 체제와 관련해 빈칸에 들어갈 알맞은 말을 써 보세요.') +
  '<div class="small mt1" style="line-height:2.1">· 기존의 내신 석차등급(상대평가) 9등급제 → ( <span class="blank" style="min-width:22mm"></span> )로 개편</div>' + tbl5 +
  '<div class="small mt1" style="line-height:2.2">· 사회·( <span class="blank" style="min-width:16mm"></span> ) 교과의 융합선택 ( <span class="blank" style="min-width:10mm"></span> )과목 : 석차등급(상대평가) 미산출<br>'
  '· 학교생활기록부 과목별 성적 정보의 대학 제공 방식 변경 : 모든 과목의 ( <span class="blank" style="min-width:22mm"></span> )가 대학에 제공</div>' +
  q(4, '활동 결과를 친구들과 이야기 나눠 보세요.') + share(30) +
  '<p class="small mt1 center muted">☞ 정답은 {{answers}}쪽에서 확인하세요.</p>'))

# ---------- 고등학교 생활 Tip : 일과 ----------
day = [('07:00', '아침 식사·등교', '#FFE7B8'), ('08:00', '조회', '#FFF1DC'), ('08:30', '1~4교시 교과 수업', '#DDF4F0'), ('12:20', '점심 식사', '#FFE7B8'),
       ('13:20', '5~7교시 교과 수업', '#DDF4F0'), ('16:20', '청소', '#F1EEFA'), ('16:30', '8~9교시 방과후학교', '#E2F0FC'), ('18:20', '저녁 식사', '#FFE7B8'),
       ('19:20', '야간 자율 학습', '#EEEBFF'), ('22:00', '휴식·취침 준비', '#F1EEFA'), ('24:00', '취침', '#E5E2EE')]
dl = ''.join('<div style="display:flex;align-items:center;gap:2.5mm;margin:.9mm 0"><span style="font-family:Jua;font-size:10.5pt;color:#5443B0;width:13mm">%s</span>'
             '<span style="flex:1;background:%s;border-radius:2mm;padding:1mm 3mm;font-size:9.4pt;font-weight:600">%s</span></div>' % (d[0], d[2], d[1]) for d in day)
tt1 = [['교과'] * 5] * 4 + [['교과', '교과', '창체', '교과', '공강'], ['교과', '교과', '창체', '교과', '공강'], ['교과', '교과', '창체', '교과', '공강']]
P(3, '<div class="tipflag" style="font-size:15pt">고등학교 생활 Tip · 하루 일과</div>'
  '<div class="grid" style="grid-template-columns:1fr 1fr;gap:5mm">'
  '<div><div class="sub" style="margin-top:0">고등학교 일과표 <small>(기숙사 생활 기준 예시)</small></div>' + dl +
  '<p class="tiny muted mt1">※ 1교시~7교시 교과 수업은 공통! 그러나 아침·저녁 일정은 학교마다 달라요.</p></div>'
  '<div><div class="sub" style="margin-top:0">고등학교 1학년 시간표 예시</div>' + timetable(tt1, hl=('창체', '공강')) +
  '<div class="box tint mt2 small" style="line-height:1.7">교과 29학점 × 6학기 = <b>174학점</b><br>창체 3학점 × 6학기 = <b>18학점</b><br>합계 <b style="color:#5443B0;font-size:11pt">192학점</b></div>'
  '<p class="tiny muted mt1">※ 공강 시간은 학교마다 다르게 운영되니 관심 있는 학교 누리집에서 확인해 보세요.</p></div></div>'
  '<div class="mt3">' + talk('모든 고등학교 1학년은 <b>공통국어, 공통수학, 공통영어, 통합사회, 통합과학(과학탐구실험), 한국사</b>를 함께 배워요. 특수목적고·직업계고는 전공 기초 과목도 배워요.', 'guide_girl', 24, 'l', True) + '</div>', pid='iii_day')

# ---------- 2. 일반고 톺아보기 ----------
P(3, sec('2', '일반고 톺아보기') + sub('가. 고등학교 교과와 비교과') +
  '<div class="grid" style="grid-template-columns:1fr 1.7fr;gap:4mm">'
  '<div class="card top"><h4>교과 (보통 교과)</h4><div class="grid" style="gap:2mm"><div style="background:#FFE7E3;border-radius:3mm;padding:2mm 3mm"><b>공통과목</b></div>'
  '<div style="background:#F6F4FB;border-radius:3mm;padding:2mm 3mm"><b>선택과목</b><div class="small">일반 선택 · 진로 선택 · 융합 선택</div></div></div></div>'
  '<div class="card top" style="border-top-color:#3194E0"><h4>비교과 (창의적 체험활동)</h4><p class="tiny muted">건전하고 다양한 활동에 스스로 참여해 나눔과 배려를 실천하고, 소질과 잠재력을 키우며 공동체 의식을 기르는 교육과정</p>'
  '<div class="grid g3 mt1" style="gap:2mm">'
  '<div style="background:#E2F0FC;border-radius:3mm;padding:2mm"><b>자율·자치활동</b><div class="tiny">주제 탐구, 적응 및 개척, 프로젝트형 봉사, 기본생활습관 형성, 관계 형성 및 소통, 공동체 자치</div></div>'
  '<div style="background:#E2F0FC;border-radius:3mm;padding:2mm"><b>동아리활동</b><div class="tiny">학술 동아리, 예술 동아리, 놀이 동아리, 교내·지역사회 봉사, 청소년 단체</div></div>'
  '<div style="background:#E2F0FC;border-radius:3mm;padding:2mm"><b>진로활동</b><div class="tiny">자아 탐색, 진로 이해, 직업 이해, 정보 탐색, 진로 준비·계획·체험</div></div></div></div></div>' +
  sub('나. 학년별 중점 추진 내용 예시') +
  '<table class="t small"><tr><th style="width:17%">구분</th><th style="width:15%">주요 시기</th><th>운영 내용</th><th style="width:24%">고려 사항</th></tr>'
  '<tr><td class="h">학교생활 적응</td><td class="center">1학년 1학기</td><td>고등학교 학습과 생활 안내</td><td></td></tr>'
  '<tr><td class="h">진로 탐색</td><td class="center">1학년</td><td>교육과정 이수 계획 세우기</td><td>진로·학업 설계와 연계</td></tr>'
  '<tr><td class="h" rowspan="2">교과 학습 연계</td><td class="center">1학년</td><td>고등학교의 교과별 평가와 성적 산출 방식 이해와 준비</td><td>교과 교육과 연계</td></tr>'
  '<tr><td class="center">전 학년</td><td>상급 학년에 필요한 최소한의 학습 수준 확보</td><td>교과 교육과 연계</td></tr>'
  '<tr><td class="h">대학·사회생활 준비</td><td class="center">2·3학년</td><td>대학 유형별(대학, 전문대학) 이해 · 대입 준비 · 사회생활 준비</td><td>진로·학업 설계와 연계</td></tr></table>'
  '<div class="mt3">' + talk('2학년부터는 <b>계열과 탐구 주제</b>에 따라 선택과목이 달라져.<br>그래서 친구와 시간표도, 시험 시간표도 다를 수 있어!', 'pencil_girl', 20, 'l', True) + '</div>' +
  src('<b>자료</b> : 이주연 외(2023), 「2022 개정 교육과정에 따른 초·중학교 교육과정 편성·운영 방안」, 330쪽 재구성 · 교육부 고시 제2022-33호'), pid='iii_gen')

tt2 = [['생명과학', '대수', '정보', '영어Ⅰ', '문학'], ['문학', '정보', '생명과학', '문학', '화학'], ['대수', '생명과학', '영어Ⅰ', '화학', '영어Ⅰ'],
       ['영어Ⅰ', '기하', '대수', '인간과 심리', '정보'], ['화학', '', '자율', '기하', '대수'], ['기하', '화학', '동아리', '보건', '인간과 심리'], ['보건', '문학', '진로', '', '생명과학']]
tt3 = [['독서와 작문', '심화 영어 독해와 작문', '윤리문제 탐구', '윤리문제 탐구', '확률과 통계'], ['확률과 통계', '독서와 작문', '스포츠 과학', '음악 감상과 비평', '사회문제 탐구'],
       ['미적분Ⅱ', '인간과 경제활동', '확률과 통계', '미적분Ⅱ', ''], ['인공지능 기초', '미적분Ⅱ', '', '독서와 작문', '음악 감상과 비평'],
       ['사회문제 탐구', '', '자율', '인간과 경제활동', '심화 영어 독해와 작문'], ['윤리문제 탐구', '사회문제 탐구', '동아리', '인공지능 기초', ''], ['심화 영어 독해와 작문', '음악 감상과 비평', '진로', '', '인공지능 기초']]
P(3, '<div class="kicker">2. 일반고 톺아보기</div>' + sub('다. 2·3학년 시간표 예시') +
  '<div class="grid g2" style="gap:4mm"><div><div class="pill solid mb1">2학년 시간표 예시</div>' + timetable(tt2, hl=('자율', '동아리', '진로', '')) + '</div>'
  '<div><div class="pill solid mb1">3학년 시간표 예시</div>' + timetable(tt3, hl=('자율', '동아리', '진로', '')).replace('<table class="tt">', '<table class="tt" style="font-size:7.6pt">') + '</div></div>'
  '<div class="box tint mt2 small"><b>학기마다 이런 과목이 달라져요</b><br>① 국어, 수학, 영어 교과(군)의 선택과목 &nbsp; ② 사회, 과학 교과(군)의 선택과목 &nbsp; ③ 체육, 예술, 기술·가정, 정보, 제2외국어, 한문, 교양 교과(군)의 선택과목<br><span class="muted">노란 칸은 공강이거나 창의적 체험활동(자율·동아리·진로) 시간이에요.</span></div>' +
  sub('라. 배우는 교과목 – 공통과목의 필수 이수 학점', '일반고, 특수목적고(산업수요 맞춤형고 제외)') +
  '<table class="t c small compact"><tr><th>교과(군)</th><th>공통과목</th><th style="width:15%">필수 이수 학점</th><th style="width:22%">자율 이수 학점</th></tr>' +
  ''.join('<tr><td class="h">%s</td><td>%s</td><td>%s</td>%s</tr>' % r for r in [
      ('국어', '공통국어1, 공통국어2', '8', '<td rowspan="9">학생의 진로와 적성을<br>고려하여 편성</td>'), ('수학', '공통수학1, 공통수학2', '8', ''), ('영어', '공통영어1, 공통영어2', '8', ''),
      ('사회<br><span class="tiny">(역사/도덕 포함)</span>', '한국사1, 한국사2 · 통합사회1, 통합사회2', '6 · 8', ''), ('과학', '통합과학1, 통합과학2 · 과학탐구실험1, 과학탐구실험2', '10', ''),
      ('체육', '', '10', ''), ('예술', '', '10', ''), ('기술·가정/정보/제2외국어/한문/교양', '', '16', ''), ('소계', '', '84', '')]) +
  '<tr><td class="h">창의적 체험활동</td><td colspan="3">18학점(288시간)</td></tr><tr><td class="h">총 이수 학점</td><td colspan="3"><b>192학점</b></td></tr></table>' +
  src('<b>자료</b> : 교육부 고시 제2022-33호 「고등학교 교육과정」 편제와 학점 배당 기준 재구성'))

subj = [
 ('국어', '공통국어1·2', '화법과 언어, 독서와 작문, 문학', '주제 탐구 독서, 문학과 영상, 직무 의사소통', '독서 토론과 글쓰기, 매체 의사소통, 언어생활 탐구'),
 ('수학', '공통수학1·2<br><span class="tiny">(기본수학1·2)</span>', '대수, 미적분Ⅰ, 확률과 통계', '기하, 미적분Ⅱ, 경제 수학, 인공지능 수학, 직무 수학', '수학과 문화, 실용 통계, 수학과제 탐구'),
 ('영어', '공통영어1·2<br><span class="tiny">(기본영어1·2)</span>', '영어Ⅰ, 영어Ⅱ, 영어 독해와 작문', '영미 문학 읽기, 영어 발표와 토론, 심화 영어, 심화 영어 독해와 작문, 직무 영어', '실생활 영어 회화, 미디어 영어, 세계 문화와 영어'),
 ('사회', '한국사1·2<br>통합사회1·2', '세계시민과 지리, 세계사, 사회와 문화, 현대사회와 윤리', '한국지리 탐구, 도시의 미래 탐구, 동아시아 역사 기행, 정치, 법과 사회, 경제, 윤리와 사상, 인문학과 윤리, 국제 관계의 이해', '여행지리, 역사로 탐구하는 현대 세계, 사회문제 탐구, 금융과 경제생활, 윤리문제 탐구, 기후변화와 지속가능한 세계'),
 ('과학', '통합과학1·2<br>과학탐구실험1·2', '물리학, 화학, 생명과학, 지구과학', '역학과 에너지, 전자기와 양자, 물질과 에너지, 화학 반응의 세계, 세포와 물질대사, 생물의 유전, 지구시스템과학, 행성우주과학', '과학의 역사와 문화, 기후변화와 환경생태, 융합과학 탐구'),
 ('체육', '–', '체육1, 체육2', '운동과 건강, 스포츠 문화, 스포츠 과학', '스포츠 생활1, 스포츠 생활2'),
 ('예술', '–', '음악, 미술, 연극', '음악 연주와 창작, 음악 감상과 비평, 미술 창작, 미술 감상과 비평', '음악과 미디어, 미술과 매체'),
 ('기술·가정<br>정보', '–', '기술·가정, 정보', '로봇과 공학세계, 생활과학 탐구, 인공지능 기초, 데이터 과학', '창의 공학 설계, 지식 재산 일반, 생애 설계와 자립, 아동발달과 부모, 소프트웨어와 생활'),
 ('제2외국어<br>한문', '–', '독일어, 프랑스어, 스페인어, 중국어, 일본어, 러시아어, 아랍어, 베트남어, 한문', '○○어 회화, 심화 ○○어, 한문 고전 읽기', '○○ 문화, 언어생활과 한자'),
 ('교양', '–', '진로와 직업, 생태와 환경', '인간과 철학, 논리와 사고, 인간과 심리, 교육의 이해, 삶과 종교, 보건', '인간과 경제활동, 논술'),
]
P(3, '<div class="kicker">2. 일반고 톺아보기</div><h1 class="sec" style="font-size:17pt">2022 개정 교육과정 보통 교과 과목 한눈에 보기</h1>'
  '<p class="small">관심 있는 과목에 <b>○</b>, 꼭 들어 보고 싶은 과목에 <b>★</b>를 표시해 보세요. 실제 개설 과목은 학교마다 달라요.</p>'
  '<table class="t compact mt1" style="font-size:8.1pt;line-height:1.38"><tr><th style="width:10%">교과(군)</th><th style="width:13%">공통과목</th><th style="width:22%;background:#9A6BD0">일반 선택</th><th style="background:#3FA45B">진로 선택</th><th style="width:24%;background:#2D93C8">융합 선택</th></tr>' +
  ''.join('<tr><td class="h">%s</td><td class="center">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in subj) + '</table>'
  '<div class="grid mt2" style="grid-template-columns:1.4fr 1fr;gap:4mm;align-items:center"><div class="box tint small">배우고 싶은 과목이 우리 학교에 개설되지 않았다면? → <b>공동교육과정</b>({{iii_joint}}쪽)으로 다른 학교나 온라인에서 들을 수 있어요.</div>'
  '<div class="qrrow" style="gap:4mm">' + qr('https://m.site.naver.com/1Bo9p', '스마트 교육과정<br>(과목별 내용 보기)', 15) + '</div></div>' +
  src('<b>자료</b> : 교육부 고시 제2022-33호 [별책 4] 「고등학교 교육과정」 보통 교과 재구성'))

def mini_tt(title, rows, note_l, note_r, color):
    h = '<div class="card" style="padding:2.5mm"><div style="font-family:Jua;font-size:12.5pt;color:%s;margin-bottom:1mm">%s</div>%s' % (color, title, timetable(rows, hl=('자율', '동아리', '진로'), rowh=8))
    return h + '<div class="pen mt1" style="font-size:12.5pt;color:%s">%s</div></div>' % (color, note_l)
ja = [['독서와 작문', '윤리문제 탐구', '영어Ⅱ', '운동과 건강', '생물의 유전'], ['미적분Ⅰ', '생물의 유전', '공강', '영어Ⅱ', '화학 반응의 세계'], ['운동과 건강', '창의적 체험활동', '생물의 유전', '윤리문제 탐구', '미적분Ⅰ'],
      ['영어Ⅱ', '독서와 작문', '미적분Ⅰ', '화학', '영어Ⅱ'], ['화학', '미적분Ⅰ', '화학', '독서와 작문', '윤리문제 탐구'], ['화학 반응의 세계', '공동교육과정', '자율', '화학 반응의 세계', '독서와 작문'], ['–', '공동교육과정', '동아리', '–', '공동교육과정']]
hw = [['독서와 작문', '사회와 문화', '영어Ⅱ', '운동과 건강', '세계 문화와 영어'], ['미적분Ⅰ', '세계 문화와 영어', '국제 관계의 이해', '영어Ⅱ', '세계사'], ['운동과 건강', '창의적 체험활동', '세계 문화와 영어', '사회와 문화', '미적분Ⅰ'],
      ['영어Ⅱ', '독서와 작문', '미적분Ⅰ', '정치', '영어Ⅱ'], ['정치', '미적분Ⅰ', '정치', '독서와 작문', '사회와 문화'], ['세계사', '국제 관계의 이해', '자율', '세계사', '독서와 작문'], ['–', '–', '동아리', '–', '국제 관계의 이해']]
P(3, '<div class="kicker">2. 일반고 톺아보기</div><h1 class="sec" style="font-size:18pt">같은 반이라도 친구마다 시간표가 달라요</h1>'
  '<p class="small">고등학교에서는 관심 분야와 진로에 따라 원하는 과목을 골라요. 같은 반 친구 <b>서윤</b>이와 <b>하린</b>이의 시간표를 보고, 두 친구의 진로 희망을 짐작해 적어 보세요.</p>'
  '<div class="grid g2 mt2" style="gap:4mm">' +
  mini_tt('서윤이의 시간표', ja, '생명공학에 관심이 있어서 ‘생물의 유전’을 골랐어. 우리 학교에 없는 실험 과목은 공동교육과정으로 듣기로 했지!', '', '#1FA796').replace('<table class="tt">', '<table class="tt" style="font-size:7.4pt">') +
  mini_tt('하린이의 시간표', hw, '정치·외교에 관심이 많아서 ‘정치’, ‘국제 관계의 이해’를 먼저 골랐어. 영어와 다른 나라 문화도 중요할 것 같아!', '', '#7A68D9').replace('<table class="tt">', '<table class="tt" style="font-size:7.4pt">') +
  '</div><div class="grid g2 mt2" style="gap:4mm">'
  '<div class="box line" style="display:flex;gap:3mm;align-items:center;border-color:#1FA796"><b style="flex:none;color:#13786B">서윤이의<br>진로 희망은?</b><div class="wbox" style="flex:1;height:14mm;margin:0"></div></div>'
  '<div class="box line" style="display:flex;gap:3mm;align-items:center;border-color:#7A68D9"><b style="flex:none;color:#5443B0">하린이의<br>진로 희망은?</b><div class="wbox" style="flex:1;height:14mm;margin:0"></div></div></div>'
  '<p class="tiny muted mt1">※ 두 시간표는 이해를 돕기 위해 꾸민 예시예요. 실제 편성은 학교마다 달라요.</p>')

joint = [('학교 간 공동교육과정', '거점학교 주관 · 온·오프라인 · 정규 수업 안에서 운영'), ('지역 연합형 공동교육과정', '교육지원청 주관 · 대학, 연구기관 등 지역사회 기관과 연계해 학생 선택형 과목 개설'),
         ('온라인 교실형 교육과정', '도교육청 주관 · 온라인으로 도시와 농어촌을 연결(농어촌 학생 우선 지원) · 도내 전 학교 대상'), ('대학 연합 공동교육과정', '대학 교수를 초빙해 거점학교에서 운영하거나 대학에 개설하는 정규 교육과정')]
P(3, '<div class="kicker">2. 일반고 톺아보기</div>' + sub('마. 교과 활동 – 배우고 싶은 과목이 우리 학교에 없다면?') +
  '<p class="small">교육과정은 학교마다 달라요. 배우고 싶은 과목이 학교에 개설되지 않았다면 <b>전북특별자치도교육청 공동교육과정</b>을 활용할 수 있어요. 다른 학교 학생들과 함께 듣는 <b>정규 교육과정</b>이에요.</p>'
  '<div class="grid g4 mt1" style="gap:2.5mm">' + ''.join('<div class="card" style="padding:3mm;border-top:2.4mm solid %s"><b style="font-size:10pt">%s</b><div class="tiny mt1">%s</div></div>' % (c, a, b) for (a, b), c in zip(joint, ['#7A68D9', '#3194E0', '#1FA796', '#EE9A2E'])) + '</div>' +
  sub('바. 비교과 활동 – 창의적 체험활동, 이렇게 해 봐요') +
  '<table class="t small" style="line-height:1.55"><tr><th style="width:18%">영역</th><th>이렇게 참여해요</th></tr>'
  '<tr><td class="h">자율·자치활동</td><td>학생이 주도적으로 기획하고 실행하는 활동이에요. 주제 탐구, 학생회 활동, 교내 행사 등에 적극적으로 참여하며 <b>리더십과 협동심</b>을 길러 보세요.</td></tr>'
  '<tr><td class="h">동아리활동</td><td>고등학교는 동아리 선택도 중요해요. 진로와 연계해 심화·발전시킬 수 있는 동아리, 나의 재능을 발휘할 수 있는 동아리를 골라 보세요.</td></tr>'
  '<tr><td class="h">진로활동</td><td>진로 적성 검사, 전공 박람회 등 학교마다 1학년 때부터 다양한 진로 프로그램을 운영해요. 능동적으로 참가하고 <b>활동 보고서와 소감문</b>을 스스로 남겨 두면 좋아요.</td></tr>'
  '<tr><td class="h">독서</td><td>독서활동상황은 대입에 직접 반영되지 않지만, 교과와 관련된 독서는 <b>교과 세부능력 및 특기사항</b>에 녹여 기록될 수 있어요. ‘한 학기 한 권 읽기’처럼 관심사와 진로에 맞는 깊이 있는 독서를 꾸준히 해 보세요.</td></tr></table>'
  '<div class="mt2">' + talk('활동을 ‘했다’보다 <b>무엇을 배우고 어떻게 달라졌는지</b>가 더 중요해!', 'guide_girl', 20, 'l', True) + '</div>' +
  src('<b>자료</b> : 전북특별자치도교육청 공동교육과정 운영 계획 · 교육부 「2024 학교생활기록부 기재요령」 재구성'), pid='iii_joint')

# ---------- 고등학교 공부 Tip ----------
def study(sub_, mid, high, how, tips, col):
    return ('<div class="card" style="padding:3mm 4mm;border-left:3mm solid %s"><div style="display:flex;gap:3mm;align-items:stretch">'
            '<div style="flex:none;width:16mm;background:%s;color:#fff;border-radius:3mm;font-family:Jua;font-size:18pt;display:flex;align-items:center;justify-content:center">%s</div>'
            '<div style="flex:1;display:grid;grid-template-columns:1fr auto 1fr auto 1.1fr;gap:2mm;align-items:center;text-align:center">'
            '<div style="background:#F6F4FB;border-radius:3mm;padding:1.6mm"><div class="tiny muted">중학교</div><div class="small">%s</div></div><b style="color:%s">➜</b>'
            '<div style="background:#F6F4FB;border-radius:3mm;padding:1.6mm"><div class="tiny muted">고등학교</div><div class="small">%s</div></div><b style="color:%s">➜</b>'
            '<div style="background:%s22;border-radius:3mm;padding:1.6mm"><div class="tiny muted">학습 방법</div><div class="small"><b>%s</b></div></div></div></div>'
            '<ul class="dot small mt1" style="--pc:%s">%s</ul></div>') % (col, col, sub_, mid, col, high, col, col, how, col, ''.join('<li>%s</li>' % t for t in tips))
P(3, '<div class="tipflag" style="font-size:15pt">고등학교 공부 Tip · 국어 · 영어 · 수학</div>'
  '<p class="small">고등학교에 들어가면 과목 수도 많아지고 학습량과 난이도가 늘어나요. 과목별 공부법을 미리 알아 두어요.</p>'
  '<div class="grid mt1" style="gap:3mm">' +
  study('국어', '작품 수가 많지만 암기로도 충분히 학습 가능', '작품 수가 많아지고 작품의 난이도와 지문 길이가 늘어남', '글의 주제와 핵심을 파악하는 훈련',
        ['지문을 분석하는 기본기를 다지려면 <b>많은 독서와 어휘력</b>이 필요해요.', '제시문을 읽을 때 나의 주관적인 생각은 빼고 <b>객관적으로 논리</b>를 파악해요.', '1학년 때 고등학교 3년 치 내용이 거의 다 나와요. 2·3학년은 살을 붙이고 난이도를 올려 되풀이하니 <b>1학년 때부터</b> 힘써요.'], '#EE6F73') +
  study('영어', '중학교까지 배우는 어휘량 약 1,300개', '고교 학습에 필요한 어휘량 약 4,000개 (약 3배)', '하루 50개씩 어휘 쌓기',
        ['지필평가는 <b>교과서 지문</b>의 단어와 표현이 기초예요. 핵심 단어, 문장, 문법 위주로 익혀요.', '듣기를 잘하려면 <b>소리 내어 읽기</b>부터! 자투리 시간에 듣기 대본을 수시로 읽어요.', '<b>문장 끊어 읽기</b> : 주어/동사/목적어/보어로 나누어 읽는 습관을 들여요.'], '#3194E0') +
  study('수학', '문제를 많이 풀기만 해도 성적 향상 가능', '중학교 수학을 바탕으로 단원별 난이도가 높고 학습량이 많음', '정의와 개념의 정확한 이해',
        ['중학교 단원이 확장되어 반복돼요. 입학 전 <b>중학교 수학 복습</b>이 필요해요.', '풀이 과정을 정확하게 이해하는 습관을 길러요.', '개념·원리 이해가 끝나면 다양한 문제를 풀되, <b>모르는 부분은 확실히</b> 알고 넘어가요.'], '#1FA796') +
  '</div>', pid='iii_study')

# ---------- 일반고 톺아보기 탐구활동 ----------
blank_tt = [['', '', '', '', '']] * 4 + [['', '', '자율', '', ''], ['', '', '동아리', '', ''], ['', '', '진로', '', '']]
def my_tt(grade):
    return ('<div class="card" style="padding:3mm"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1.5mm"><b>%s학년 1·2학기 <span class="blank" style="min-width:16mm"></span> 계열 지원을 희망하는 <span class="blank" style="min-width:16mm"></span>의 시간표</b></div>'
            '<div style="display:grid;grid-template-columns:1fr 38mm;gap:3mm">%s<div><div class="pill">나의 진로 희망 계열</div><div class="wbox" style="height:27mm"></div><div class="pill mt1">나의 진로 탐구 주제</div><div class="wbox" style="height:27mm"></div></div></div></div>') % (grade, timetable(blank_tt, hl=('자율', '동아리', '진로'), rowh=9))
P(3, ws('일반고 톺아보기 ①  나만의 시간표 만들기',
  '<p class="small mt1">{{iii_gen}}~{{iii_joint}}쪽의 과목 표와 시간표 예시를 참고해 가상의 시간표를 만들어 보세요. <span class="muted">(자율·동아리·진로 수업 요일과 시간은 바뀔 수 있어요.)</span></p>' +
  '<div class="mt1">' + my_tt(2) + '</div><div class="mt2">' + my_tt(3) + '</div>'), pid='iii_gen_ws')

P(3, ws('일반고 톺아보기 ②  창의적 체험활동 계획',
  q(1, '알찬 고등학교 생활을 위해 창의적 체험활동을 미리 계획해 보세요.') +
  '<div class="grid g3 mt1" style="gap:2.5mm">' + ''.join('<div style="background:%s;border-radius:3mm;padding:2mm 3mm"><b>%s</b><div class="tiny">%s</div></div>' % x for x in [
      ('#FFEDEB', '자율·자치활동', '주제 탐구 · 적응 및 개척 · 프로젝트형 봉사 · 기본생활습관 형성 · 관계 형성 및 소통 · 공동체 자치'),
      ('#FFF1DC', '동아리활동', '학술 · 예술 · 놀이 동아리 · 교내 봉사 · 지역사회 봉사 · 청소년 단체'),
      ('#E2F0FC', '진로활동', '자아 탐색 · 진로 이해 · 직업 이해 · 정보 탐색 · 진로 준비 · 진로 계획 · 진로 체험')]) + '</div>'
  '<table class="t small mt2"><tr><th style="width:8%"></th><th style="width:20%">활동 영역</th><th>하고 싶은 활동과 그 이유</th></tr>' +
  ''.join('<tr><td class="center">%d</td><td class="h">%s</td><td style="height:11.5mm"></td></tr>' % (i + 1, a) for i, a in enumerate(['자율활동 1', '자율활동 2', '동아리활동', '진로활동 1', '진로활동 2', '진로활동 3'])) + '</table>' +
  q(2, '다음 괄호 안에 들어갈 일반고의 특징을 써 보세요.') +
  '<div class="box tint mt1" style="line-height:2.25;font-size:10pt">① 고등학교 교과 수업은 ( <span class="blank" style="min-width:12mm"></span> )분 동안 진행된다.<br>'
  '② 학기 중 학업성취율이 ( <span class="blank" style="min-width:12mm"></span> )에 이르지 못하면 보충 과정을 이수해야 한다.<br>'
  '③ 1학년 때는 ( <span class="blank" style="min-width:18mm"></span> ) 교과를 배우고, 2·3학년 때는 ( <span class="blank" style="min-width:18mm"></span> ) 교과를 배운다.<br>'
  '④ ( <span class="blank" style="min-width:8mm"></span> )학년 때는 친구와 시간표가 같고, ( <span class="blank" style="min-width:12mm"></span> )학년은 시간표가 다를 수 있다.<br>'
  '⑤ 일반고는 1년 동안 교과 ( <span class="blank" style="min-width:10mm"></span> )학점을 이수하고, 3년 6학기 동안 교과 ( <span class="blank" style="min-width:12mm"></span> )학점을 이수한다.</div>'
  '<p class="small mt1 center muted">☞ 정답은 {{answers}}쪽에서 확인하세요.</p>'))

# 마인드맵 진로 로드맵
mm = r"""
<svg viewBox="0 0 176 196" width="100%" style="display:block;font-family:Pretendard">
 <g stroke-width="2.2" fill="none" stroke-linecap="round">
  <path d="M88 98 C70 80,58 60,46 40" stroke="#EE6F73"/><path d="M88 98 C106 80,118 60,130 40" stroke="#EE9A2E"/>
  <path d="M88 98 C66 98,52 98,40 98" stroke="#1FA796"/><path d="M88 98 C110 98,124 98,136 98" stroke="#3194E0"/>
  <path d="M88 98 C70 116,58 136,46 156" stroke="#7A68D9"/><path d="M88 98 C106 116,118 136,130 156" stroke="#5B4B8A"/>
 </g>
 <circle cx="88" cy="98" r="21" fill="#2A2340"/><circle cx="88" cy="98" r="24" fill="none" stroke="#2A2340" stroke-dasharray="2 2"/>
 <text x="88" y="95" text-anchor="middle" font-family="Jua" font-size="7.5" fill="#fff">나의</text><text x="88" y="104" text-anchor="middle" font-family="Jua" font-size="7.5" fill="#fff">진로 로드맵</text>
</svg>"""
def node(x, y, w, col, title, qtext, lines=4):
    return ('<div style="position:absolute;left:%smm;top:%smm;width:%smm;background:#fff;border:2px solid %s;border-radius:4mm;padding:2mm 3mm">'
            '<div style="font-family:Jua;font-size:13pt;color:%s">%s</div><div class="tiny" style="color:#555068;line-height:1.35">%s</div>%s</div>') % (
        x, y, w, col, col, title, qtext, ''.join('<div style="border-bottom:1.3px dotted #C9C3D7;height:8mm"></div>' for _ in range(lines)))
P(3, ws('일반고 톺아보기 ③  나의 진로 로드맵',
  '<p class="small mt1">내 꿈을 이루기 위한 고등학교 3년의 계획을 마인드맵으로 정리해 보세요. 가운데에서 가지를 따라가며 큰 글씨로 적어요.</p>'
  '<div style="position:relative;height:205mm;margin-top:2mm">'
  '<div style="position:absolute;left:0;top:0;width:100%;height:100%;display:flex;align-items:center;justify-content:center">' + mm.replace('width="100%"', 'width="128mm"') + '</div>' +
  node(0, 0, 66, '#EE6F73', '① 진로', '대학을 졸업한 뒤(또는 고교 졸업 뒤) 어떤 일을 하고 싶나요?') +
  node(106, 0, 66, '#EE9A2E', '② 선택과목', '어떤 계열을 공부하고 싶나요? 일반·진로·융합 선택에서 골라 보세요.') +
  node(0, 76, 50, '#1FA796', '③ 동아리', '어떤 동아리에 들어가고 싶나요?', 3) +
  node(122, 76, 50, '#3194E0', '④ 독서 계획', '진로와 관련된 책 3권을 써 보세요.', 3) +
  node(0, 142, 66, '#7A68D9', '⑤ 방과 후 계획', '정규 수업이 끝난 뒤의 계획은? (방과후학교, 야간 자율 학습 등)', 3) +
  node(106, 142, 66, '#5B4B8A', '⑥ 진로활동 프로그램', '가고 싶은 고등학교 누리집을 참고해 관심 있는 활동을 적어 보세요.', 3) +
  '</div>'))

# ---------- 3. 특수목적고 톺아보기 ----------
sp2 = [['창체', '고급화학', '고급지구', '고급화학', ''], ['고급생명', '고급화학', '정보과학', '고급지구', '심화수학Ⅱ'], ['정보과학', '고급생명', '고급물리', '고급물리', '한국사'],
       ['심화수학Ⅱ', '고급생명', '심화수학Ⅱ', '고급물리', '체육'], ['고급지구', '언매', '창체', '심화수학Ⅱ', '영어Ⅰ'], ['한국사', '영어Ⅰ', '창체', '심화수학Ⅱ', '심화수학Ⅱ'], ['언매', '한국사', '영어Ⅰ', '언매', '']]
sp3 = [['창체', '과학A', '고급수학Ⅰ', '정보융합', ''], ['진로영어', '과학A', '과학B', '문학', '고급수학Ⅰ'], ['고급수학Ⅰ', '고급수학Ⅰ', '과학B', '진로영어', '고급수학Ⅰ'],
       ['문학', '문학', '고급수학Ⅰ', '사문탐', '사문탐'], ['고급수학Ⅰ', '정보융합', '창체', '운동', '융탐/AP'], ['과학B', '운동', '창체', '과학A', '융탐/AP'], ['과학B', '진로영어', '창체', '과학A', '융탐/AP']]
P(3, sec('3', '특수목적고 톺아보기', '실제 과학고의 2024학년도 시간표 예시예요. 일반고와 무엇이 다른지 비교해 보세요.') +
  '<div class="grid" style="grid-template-columns:1.35fr 1fr;gap:4mm;align-items:center"><div><div class="pill solid mb1">가. 2학년 시간표 예시</div>' + timetable(sp2, hl=('창체',)) + '</div>' +
  talk('학기마다 국어(언매·독서), 수학(심화수학Ⅱ·고급수학), 영어(영어Ⅰ·Ⅱ) 과목이 달라지고, 1학기에는 <b>고급과학</b>, 2학기에는 <b>실험 과목</b>을 배워!', 'guide_girl', 18, 'l', True) + '</div>'
  '<div class="grid mt2" style="grid-template-columns:1.35fr 1fr;gap:4mm;align-items:center"><div><div class="pill solid mb1">나. 3학년 시간표 예시</div>' + timetable(sp3, hl=('창체',)) + '</div>' +
  talk('3학년은 학기마다 국어(문학·화작), 수학(고급수학Ⅰ·Ⅱ)이 달라지고, 진로영어, 과학A·B, 융합탐구/AP, 사회문제탐구, 정보융합 등을 배워!', 'pencil_girl', 16, 'l', True) + '</div>'
  '<div class="box tint mt2" style="display:flex;align-items:center;gap:5mm"><div style="flex:1"><h4>특수목적고에서 배우는 과목이 궁금하다면 ▶</h4><div class="small">학교별 교육과정 편성표를 확인해 보세요.</div></div>'
  '<div class="qrrow" style="gap:5mm">' + qr('https://m.site.naver.com/1Bo6J', '전북과학고<br>편성표', 15) + qr('https://m.site.naver.com/1Bo6S', '전북외고<br>편성표', 15) + qr('https://m.site.naver.com/1Bo6X', '상산고<br>편성표', 15) + '</div></div>', pid='iii_sp')

P(3, ws('특수목적고 톺아보기',
  q(1, '관심 있는 특수목적고(또는 자율형 사립고)를 고르고, 그 이유를 써 보세요.') + wlines(25) +
  q(2, '선택한 학교의 1학년이 배우는 교과에 대해 써 보세요.') + wlines(25) +
  q(3, '선택한 학교에서 2학년 때 배우고 싶은 교과와 그 이유를 써 보세요.') + wlines(25) +
  q(4, '선택한 학교에서 3학년 때 배우고 싶은 교과와 그 이유를 써 보세요.') + wlines(25) +
  q(5, '그 학교에 진학한다면 어떤 생활을 하고 싶은지 써 보세요.') + wlines(25) +
  q(6, '활동 결과를 친구들과 이야기 나눠 보세요.') + share(26)))

# ---------- 성적 관리 Tip ----------
comp = [('창의적 사고 역량', '비판적·창의적 사고 역량', '연결 역량', '', '창의적 사고력', '융합적 사고 역량'),
        ('지식정보처리 역량', '디지털·미디어 역량', '정보 처리 역량', '지식정보처리 역량', '비판적 사고력', '디지털 소양'),
        ('협력적 소통 역량', '의사소통 역량', '의사소통 역량', '의사소통 역량', '문제 해결력 및 의사 결정력', '과학적 의사 결정 능력'),
        ('공동체 역량', '공동체·대인관계 역량', '', '공동체 역량', '정보 활용 능력', '민주시민 의식'),
        ('심미적 감성 역량', '문화 향유 역량', '', '', '의사소통 및 협업 능력', '생태 소양'),
        ('자기관리 역량', '자기 성찰·계발 역량', '', '자기관리 역량', '', '')]
P(3, '<div class="tipflag" style="font-size:15pt">고등학교 성적 관리 Tip</div>'
  '<div class="sub" style="margin-top:1mm"><span class="pill solid" style="font-family:Pretendard">Tip 1</span> 2025학년도 입학생부터 성적표는 이렇게 나와요</div>'
  '<table class="t c small"><tr><th>학기</th><th>교과</th><th>과목</th><th>학점</th><th style="background:#E0607A">원점수 / 과목평균</th><th style="background:#3D6FE0">성취도(수강자 수)</th><th style="background:#3D6FE0">성취도별 분포 비율</th><th style="background:#3D6FE0">석차등급</th></tr>'
  '<tr><td rowspan="2">1</td><td>국어</td><td>문학</td><td>4</td><td>91 / 75.2</td><td>A(159)</td><td class="tiny">A(25.5) B(20.5) C(23.5) D(18.7) E(11.8)</td><td><b>1</b></td></tr>'
  '<tr><td>수학</td><td>대수</td><td>4</td><td>91 / 60.2</td><td>A(159)</td><td class="tiny">A(11.9) B(15.7) C(21.5) D(23.7) E(27.2)</td><td><b>1</b></td></tr></table>'
  '<div class="grid g2 mt1 small"><div class="box tint" style="padding:2.5mm 3.5mm">☞ <b>표준편차는 적지 않아요.</b></div><div class="box tint" style="padding:2.5mm 3.5mm">★ <b>상대평가(1~5등급)와 절대평가(A~E)를 함께</b> 적어요. (예체능 등 제외)</div></div>'
  '<div class="sub"><span class="pill solid" style="font-family:Pretendard">Tip 2</span> 학생부 준비 – 교과 세부능력 및 특기사항</div>'
  '<p class="small">중학교처럼 고등학교도 교과마다 배우는 내용과 특성이 달라요. 교과 수업에서 성장한 모습을 아래 <b>역량(능력)</b>과 연결해 학생부 교과 세부능력 및 특기사항에 기록해요.</p>'
  '<table class="t c compact mt1" style="font-size:8.3pt"><tr><th style="width:18%">2022 개정<br>핵심역량</th><th>국어과</th><th>수학과</th><th>영어과</th><th>사회과</th><th>과학과</th></tr>' +
  ''.join('<tr><td class="h">%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in comp) + '</table>'
  '<p class="tiny muted mt1">※ 교과별 역량은 2022 개정 교육과정 교과 교육과정의 ‘교과 역량’을 원자료에 따라 정리한 것으로, 같은 줄의 역량이 꼭 일대일로 대응하지는 않아요.</p>'
  '<div class="mt2">' + talk('수업 시간의 <b>질문 하나, 발표 하나</b>가<br>세특의 한 줄이 돼!', 'pencil_girl', 18, 'l', True) + '</div>' +
  src('<b>자료</b> : 교육부(2024), 「학교생활기록부 기재요령(고등학교)」 · 교육부 고시 제2022-33호 교과 교육과정 재구성'), pid='iii_grade')

# ---------- 4. 직업계고 톺아보기 ----------
v2 = [['공중', '미술', '보간', '보간', '간초'], ['인체', '공중', '간초', '인체', '영Ⅰ'], ['환경', '간영', '미술', '간초', '철학'], ['한사', '인체', '수Ⅰ', '한사', '진로'],
      ['운동', '진업', '문학', '운동', '기무'], ['기무', '한사', '인체', '동아리', '기무'], ['기무', '간초', '독서', '동아리', '']]
v3 = [['미전', '애니', '스생', '애니', '확통'], ['미전', '애니', '화작', '애니', '평형'], ['확통', '평형', '캐릭', '캐릭', '평형'], ['스생', '평형', '캐릭', '캐릭', '미사'],
      ['진업', '영Ⅱ', '미사', '자율', '진로'], ['진업', '미전', '영Ⅱ', '창체', '사탐'], ['미사', '미전', '독서', '창체', '영Ⅱ']]
P(3, sec('4', '직업계고 톺아보기', '보건간호과(2학년)와 미술 관련 학과(3학년) 시간표 예시예요. 일반 교과와 전공 교과가 함께 있어요.') +
  '<div class="grid" style="grid-template-columns:1.35fr 1fr;gap:4mm;align-items:center"><div><div class="pill solid mb1">가. 2학년 시간표 예시</div>' + timetable(v2, hl=('보간', '간초', '기무', '인체')) + '</div>'
  '<div><div class="box tint tiny" style="line-height:1.6"><b>전공 과목(노란 칸)</b><br>인체 : 인체 구조와 기능<br>보간 : 보건간호<br>간초 : 간호의 기초<br>기무 : 기초간호임상실무</div><div class="mt1">' +
  talk('학기마다 일반 교과의 선택과목이 달라지고, 학과마다 <b>전공 교과</b>를 배워!', 'guide_girl', 15, 'l', True) + '</div></div></div>'
  '<div class="grid mt2" style="grid-template-columns:1.35fr 1fr;gap:4mm;align-items:center"><div><div class="pill solid mb1">나. 3학년 시간표 예시</div>' + timetable(v3, hl=('미전', '애니', '캐릭', '미사')) + '</div>'
  '<div><div class="box tint tiny" style="line-height:1.6"><b>전공 과목(노란 칸)</b><br>미전 : 미술 전공<br>미사 : 미술사<br>캐릭 : 캐리커처<br>애니 : 애니메이션</div><div class="mt1">' +
  talk('3학년이 되면 <b>산업 현장 체험</b>과 전공 실무 실습에 참여하기도 해!', 'pencil_girl', 14, 'l', True) + '</div></div></div>', pid='iii_voc')

path = [('1학년', '#EE8A8A', ['적성을 찾아 특성화고·마이스터고 입학', '진로가 비슷한 친구들과 미래의 목표 그려 가기', '성적을 뒤집어 적성! 적성을 찾아가는 전공 수업', '전공·창업 동아리 활동으로 새로운 경험 쌓기', '직업·진로 검사로 내 꿈에 대한 고민']),
        ('2학년', '#3FBF8C', ['학과 내·학과 간 고교학점제를 통한 세부 코스 선택', '학교 행사에 참여하고 자격증을 취득하며 꿈키움 포인트 쌓기', '글로벌 인턴십을 통한 해외 연수 경험', '취업박람회를 통해 근무하고 싶은 기업 찾아보기', '공무원 취업 준비 – 경쟁률도 낮고 과목 수도 3개라 수월!']),
        ('3학년', '#8B78D6', ['국내 취업 : 도제식 교육훈련으로 숙련 기술인 될래!', '글로벌 인턴십 : 글로벌 현장 체험을 살려 해외 취업 가 보자!', '일반 대학 진학 : 전공에 대해 공부를 좀 더 해 보고 싶어!', '조기취업형 계약학과 : 조기 취업을 계약하고 대학에서 실무 교육 받을래!', '일학습병행 : 진학과 취업 두 가지를 함께 할래!'])]
pc = ''
for g, c, items in path:
    pc += ('<div class="card" style="padding:3mm 4mm;border:2px solid %s"><div style="display:flex;align-items:center;gap:3mm;margin-bottom:1.5mm"><span style="background:%s;color:#fff;font-family:Jua;font-size:14pt;border-radius:10mm;padding:.5mm 5mm">%s</span></div>'
           '<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:2mm">%s</div></div>') % (c, c, g, ''.join(
        '<div style="background:%s18;border-radius:3mm;padding:2mm;font-size:8.6pt;line-height:1.4;position:relative"><span style="font-family:Jua;color:%s;font-size:11pt">%d</span><br>%s</div>' % (c, c, i + 1, t) for i, t in enumerate(items)))
P(3, '<div class="kicker">4. 직업계고 톺아보기</div>' + sub('다. 직업계고 3년 동안의 주요 활동') +
  '<div class="grid" style="gap:2.5mm">' + pc + '</div>'
  '<div class="grid g3 mt2" style="gap:3mm;text-align:center">' + ''.join('<div style="background:%s;color:#fff;border-radius:4mm;padding:2.5mm;font-family:Jua;font-size:15pt">%s</div>' % x for x in [('#5B4B8A', '취업'), ('#3194E0', '진학'), ('#1FA796', '취업 + 진학')]) + '</div>'
  '<div class="box tint mt2" style="display:flex;align-items:center;gap:5mm"><div style="flex:1"><h4>직업계고 진로 가이드북</h4><div class="small">전북 직업계고의 학과, 취업·진학 정보를 한 권에 담은 전북특별자치도교육청 자료예요.</div></div>' +
  qr('https://www.jbe.go.kr/job/board/list.jbe?boardId=BBS_0000172&menuCd=DOM_000001402005000000&contentsSid=1029&cpath=%2Fjob', '직업계고<br>진로 가이드북', 17) + '</div>' +
  src('<b>자료</b> : 전북특별자치도교육청, 「2025 직업계고 진로 가이드북」 재구성'))

P(3, ws('직업계고 톺아보기',
  q(1, '관심 있는 직업계고를 고르고, 희망 학과를 써 보세요.') + wlines(22) +
  q(2, '선택한 직업계고에서 1학년 때 배우고 싶은 교과에 대해 써 보세요.') + wlines(24) +
  q(3, '선택한 직업계고에서 2학년 때 배우고 싶은 교과에 대해 써 보세요.') + wlines(24) +
  q(4, '선택한 직업계고에서 3학년 때 배우고 싶은 교과에 대해 써 보세요.') + wlines(24) +
  q(5, '직업계고에 진학한다면 어떤 자격증을 따고 싶나요? 그 이유도 써 보세요.') + wlines(26) +
  q(6, '활동 결과를 친구들과 이야기 나눠 보세요.') + share(26)))

# ---------- 수능 Tip ----------
csat = [('국어', '45', '5지선다형', '2, 3', '100', '80', '공통 : 화법과 언어, 독서와 작문, 문학'),
        ('수학', '30', '5지선다형 · 단답형(30%)', '2, 3, 4', '100', '100', '공통 : 대수, 미적분Ⅰ, 확률과 통계'),
        ('영어', '45', '5지선다형 (듣기 17문항)', '2, 3', '100', '70', '영어Ⅰ, 영어Ⅱ 바탕의 다양한 소재'),
        ('한국사 (필수)', '20', '5지선다형', '2, 3', '50', '30', '한국사 기본 소양 핵심 내용'),
        ('사회 탐구', '25', '5지선다형', '1.5, 2, 2.5', '50', '40', '<b>통합사회</b>'),
        ('과학 탐구', '25', '5지선다형', '1.5, 2, 2.5', '50', '40', '<b>통합과학</b> (사회·과학탐구 선택자는 두 영역 모두 응시, 점수 따로 산출)'),
        ('직업 탐구', '25', '5지선다형', '1.5, 2, 2.5', '50', '40', '성공적인 직업생활'),
        ('제2외국어/한문', '과목당 20', '5지선다형', '2, 3', '과목당 50', '과목당 30', '독일어, 프랑스어, 스페인어, 중국어, 일본어, 러시아어, 아랍어, 베트남어, 한문 9과목 중 택 1')]
sched = [('1교시', '국어', '08:40~10:00 (80분)'), ('2교시', '수학', '10:30~12:10 (100분)'), ('3교시', '영어', '13:10~14:20 (70분)'),
         ('4교시', '한국사 · 사회·직업탐구 · 과학탐구', '14:50~17:10'), ('5교시', '제2외국어/한문', '17:35~18:05 (30분)')]
P(3, '<div class="tipflag" style="font-size:15pt">대학수학능력시험 Tip · 2028학년도 수능</div>'
  '<p class="small">지금 중학교 3학년이 고3이 되어 치르는 수능은 2028학년도부터 바뀐 체제로 치러져요. <b>선택과목 없이 모두가 같은 과목</b>을 보는 ‘통합형·융합형’ 수능이에요.</p>'
  '<div class="sub">2028학년도 수능 시험 및 점수 체제</div>'
  '<table class="t c compact" style="font-size:8.3pt;line-height:1.35"><tr><th style="width:13%">영역</th><th style="width:8%">문항 수</th><th style="width:15%">문항 유형</th><th style="width:10%">문항별 배점</th><th style="width:8%">만점</th><th style="width:8%">시간(분)</th><th>출제 범위</th></tr>' +
  ''.join('<tr><td class="h">%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td style="text-align:left">%s</td></tr>' % r for r in csat) + '</table>'
  '<div class="grid mt2" style="grid-template-columns:1.25fr 1fr;gap:4mm">'
  '<div><div class="sub" style="margin-top:0">시험 시간표 <small>(일반 수험생 기준)</small></div><table class="t small compact"><tr><th style="width:18%">교시</th><th>시험 영역</th><th style="width:38%">시간</th></tr>' +
  ''.join('<tr><td class="h">%s</td><td>%s</td><td class="center">%s</td></tr>' % r for r in sched) + '</table>'
  '<p class="tiny muted mt1">입실 완료 08:10 · 시험 종료 18:05 (이전보다 20분 늘어남)</p></div>'
  '<div><div class="sub" style="margin-top:0">성적통지표는 이렇게</div><table class="t c tiny compact"><tr><th>영역</th><th>한국사</th><th>국어</th><th>수학</th><th>영어</th><th>사회·과학·직업</th><th>제2외/한문</th></tr>'
  '<tr><td class="h">표준점수</td><td>–</td><td>○</td><td>○</td><td>–</td><td>○</td><td>–</td></tr><tr><td class="h">백분위</td><td>–</td><td>○</td><td>○</td><td>–</td><td>○</td><td>–</td></tr><tr><td class="h">등급</td><td>○</td><td>○</td><td>○</td><td>○</td><td>○</td><td>○</td></tr></table>'
  '<p class="tiny muted mt1">한국사·영어·제2외국어/한문은 <b>등급만</b> 기재해요(절대평가). 등급은 9등급 체제를 유지해요.</p></div></div>' +
  src('<b>자료</b> : 교육부(2023. 12. 27.), 「2028 대학입시제도 개편 확정안」 · 교육부·한국교육과정평가원(2025. 1.), 2028학년도 수능 시험 영역 및 시간표 발표 재구성'), pid='iii_csat')
