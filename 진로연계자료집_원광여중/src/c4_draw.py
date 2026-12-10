# -*- coding: utf-8 -*-
# Ⅳ. 고등학교 그려보기
divider(4, 'Ⅳ', '고등학교 그려보기',
 '고등학교 1년은 어떻게 흘러갈까요? 3월 입학부터 이듬해 2월까지, 고등학생의 한 해를 달력처럼 펼쳐 보았어요.<br>'
 '한 해의 흐름을 알고 나면 <span class="hl">언제 무엇을 준비해야 할지</span>가 보입니다. '
 '내가 다닐 고등학교의 1년을 미리 그려 봅시다.',
 [('고등학교 1년 살이 · 연간 교육활동', 'iv_year'), ('고등학교 1학년 그려보기', 'iv_ws')], 'p4')

months = [
 (3, '#EE6F73', ['개학 · 입학식', '교육과정 설명회', '상담 주간, 방과후학교 시작', '3월 하순 <b>전국연합학력평가</b>']),
 (4, '#F08A6C', ['최소 성취수준 미도달 예방 지도', '학생 유형 진단 · 학업 검사', '영어 듣기 평가', '수행평가']),
 (5, '#EE9A2E', ['과목 수요 조사', '예방 지도', '<b>중간고사</b> (4월 말~5월 초)', '<b>수행평가 집중</b> (5월 2주~6월 2주)']),
 (6, '#E5B22A', ['과목 수요 조사 및 상담', '예방 지도', '6월 초 <b>전국연합학력평가</b>', '6월 중순까지 수행평가']),
 (7, '#7FBF4A', ['1차 과목 선택 조사 · 진로 상담', '미도달 학생 보충 지도', '<b>기말고사</b> (6월 말~7월 초)', '여름방학 · 방과후학교']),
 (8, '#1FA796', ['개학 · 2학기 방과후학교', '1학기 성적 분석 · 과목 설계 상담', '2차 과목 선택 조사']),
 (9, '#22A2B8', ['미도달 예상 학생 지도', '2학기 수행평가', '3차 과목 선택 조사', '9월 초 <b>전국연합학력평가</b>']),
 (10, '#3194E0', ['교과서 주문', '과목 변경 신청 상담 · 분석', '2학기 수행평가', '<b>중간고사</b> (9월 말~10월 초)']),
 (11, '#5A7FE0', ['과목 변경 신청', '<b>수행평가 집중</b> (10월 2주~11월 2주)', '11월 <b>전국연합학력평가</b>']),
 (12, '#7A68D9', ['수강 신청 정정', '<b>기말고사</b> (11월 말~12월 초)', '학교생활기록부 기록 (세특)']),
 (1, '#9A68C9', ['겨울방학', '방과후학교', '미도달 학생 보충 지도']),
 (2, '#C46AA8', ['새 학기 준비', '학교생활기록부 점검 · 수정', '새 학년 반 편성']),
]
cal = ''.join(
  '<div style="background:#fff;border:1.6px solid %s;border-radius:4mm;overflow:hidden;display:flex;flex-direction:column">'
  '<div style="background:%s;color:#fff;font-family:Jua;font-size:15pt;padding:1.2mm 3.5mm;display:flex;justify-content:space-between;align-items:baseline">'
  '<span>%d월</span><span style="font-size:8.5pt;opacity:.9">%s</span></div>'
  '<ul style="margin:0;padding:2mm 3mm 2.4mm 6.5mm;font-size:8.6pt;line-height:1.5;flex:1">%s</ul></div>'
  % (c, c, m, '1학기' if 3 <= m <= 7 else ('2학기' if m >= 8 else '방학·준비'), ''.join('<li>%s</li>' % x for x in it))
  for m, c, it in months)
P(4, sec('1', '고등학교 1년 살이', '고등학교의 한 해는 시험·수행평가·과목 선택이 맞물려 돌아가요. 달마다 무슨 일이 있는지 살펴볼까요?') +
  '<div class="grid g3" style="gap:3mm">' + cal + '</div>' +
  '<div class="grid g2 mt2" style="align-items:center"><div>' +
  talk('고등학교 유형별로 크게 다르지 않아서 <b>일반고 하나만 예시</b>로 보여 줄게. 학교마다 날짜는 조금씩 달라!', w=24) +
  '</div><div class="box tint small" style="padding:3mm 4mm"><h4>눈여겨볼 점</h4>'
  '· 과목 선택 조사는 <b>1년에 세 번</b>(7·8·9월) 이루어지고, 10~11월에 바꿀 기회가 있어요.<br>'
  '· 시험 기간 직전에 <b>수행평가가 몰리는 시기</b>가 있으니 미리 계획해요.<br>'
  '· 학교생활기록부는 12월과 2월에 정리돼요.</div></div>' +
  src('<b>자료</b> : 전북특별자치도교육청 진로연계교육 자료집(2025) 고등학교 연간 교육활동 예시 재구성 · 학교별 학사 일정은 해마다 달라요'), pid='iv_year')

P(4, ws('고등학교 그려보기',
  q(1, '내가 진학하고 싶은 고등학교의 <b>유형</b>과 <b>학교 이름</b>, 그리고 <b>그 이유</b>를 써 보세요.') +
  '<table class="t small mt1"><tr><th style="width:22%;height:13mm">고등학교 유형</th><td></td><th style="width:22%">학교 이름</th><td></td></tr>'
  '<tr><th>선택한 이유</th><td colspan="3" style="height:30mm"></td></tr></table>' +
  q(2, '그 학교에 입학한다면, 1학년 동안 <b>달마다 무엇을 하고 싶은지</b> 계획해 보세요.') +
  '<table class="t small mt1"><tr><th style="width:13%">시기</th><th>하고 싶은 일 · 목표</th><th style="width:30%">그렇게 계획한 이유</th></tr>' +
  ''.join('<tr><td class="h center">%s</td><td style="height:16mm"></td><td></td></tr>' % x for x in
          ['3~4월', '5~6월', '7~8월<br><span class="tiny">여름방학</span>', '9~10월', '11~12월', '1~2월<br><span class="tiny">겨울방학</span>']) + '</table>' +
  q(3, '활동 결과를 친구들과 이야기 나눠 보세요.') + share()), pid='iv_ws')
