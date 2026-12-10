# -*- coding: utf-8 -*-
# Ⅴ. '나'의 진로 돋보기
NV = 'https://m.site.naver.com/'
divider(5, 'Ⅴ', '‘나’의 진로 돋보기',
 '고등학교 다음에는 어떤 길이 있을까요? <b>대학 진학</b>과 <b>취업</b>, 두 갈래 길을 돋보기로 미리 들여다봅니다.<br>'
 '그리고 지금, 중학교 3학년의 하루하루를 슬기롭게 보내는 방법도 함께 알아봐요. '
 '<span class="hl">멀리 보되, 오늘 한 걸음</span>부터!',
 [('대입 미리 보기', 'v_univ'), ('취업 미리 보기', 'v_job'), ('슬기로운 중3 생활', 'v_life')], 'p5')

def qa(qtext):
    return ('<div style="display:flex;gap:2.5mm;align-items:center;margin:1mm 0 2.5mm">'
            '<span style="flex:none;width:9mm;height:9mm;border-radius:50%%;background:var(--pc);color:#fff;font-family:Jua;font-size:14pt;display:grid;place-items:center">Q</span>'
            '<span style="font-family:Jua;font-size:13.5pt;color:var(--pd)">%s</span></div>') % qtext
def act(tag, prompt, inner, h=30):
    return ('<div class="box dash mt2" style="padding:3mm 4mm"><span class="pill solid">%s</span> '
            '<b style="font-size:10pt">%s</b>%s</div>') % (tag, prompt, inner)
def fieldrow(lbl, h=11):
    return '<div style="display:flex;gap:3mm;align-items:flex-end;margin-top:2mm"><b class="small" style="flex:none;width:30mm">· %s</b><div style="flex:1;border-bottom:1.4px dashed var(--line);height:%smm"></div></div>' % (lbl, h)

# ---------- 1. 대입 미리 보기 ----------
P(5, sec('1', '대입 미리 보기', '대학에 가는 길은 하나가 아니에요. 수시와 정시, 그리고 다양한 전형을 알아봅시다.') +
  qa('대학 진학을 위한 다양한 방법을 알고 있나요?') +
  '<table class="t small"><tr><th style="width:16%">구분</th><th>수시 전형</th><th>정시 전형</th></tr>'
  '<tr><td class="h">특징</td><td>4년제 대학은 <b>최대 6회</b> 지원 가능 · 정시보다 제도가 다양해요 · 수시에 합격하면 정시 지원은 할 수 없어요</td><td>주로 <b>수능 성적</b>으로 평가 · 4년제 대학은 <b>최대 3회</b>(가·나·다군) 지원 가능</td></tr>'
  '<tr><td class="h">전형 유형</td><td>학생부교과 · 학생부종합 · 논술 · 실기</td><td>수능 위주 · 실기 위주</td></tr>'
  '<tr><td class="h">모집 시기</td><td class="center">9월</td><td class="center">12월</td></tr>'
  '<tr><td class="h">내신 반영 기간</td><td class="center">1학년 1학기 ~ 3학년 1학기</td><td class="center">1학년 1학기 ~ 3학년 2학기 <span class="tiny">(반영 대학의 경우)</span></td></tr></table>'
  '<div class="grid g2 mt2" style="gap:3mm"><div style="display:flex;border-radius:3.5mm;overflow:hidden;border:1.6px solid var(--line)"><div style="background:#3B3550;color:#fff;font-family:Jua;font-size:14pt;padding:3mm;display:grid;place-items:center;width:22mm;text-align:center">교과<br>영역</div><div style="padding:3mm 4mm" class="small"><b>= 내신 성적</b><br>지필평가 + 수행평가</div></div>'
  '<div style="display:flex;border-radius:3.5mm;overflow:hidden;border:1.6px solid var(--line)"><div style="background:#E0403F;color:#fff;font-family:Jua;font-size:14pt;padding:3mm;display:grid;place-items:center;width:22mm;text-align:center">비교과<br>영역</div><div style="padding:3mm 4mm" class="small">출결 상황 · 창의적 체험활동 · 세부능력 및 특기사항 · 행동특성 및 종합의견 등</div></div></div>' +
  '<div class="mt3">' + qa('다양한 대입 전형! 나에게 맞는 전형은 무엇일까?') + '</div>' +
  '<div class="grid g2" style="gap:3mm">' + ''.join(
    '<div class="card" style="border-left:2.4mm solid %s;padding:3mm 4mm"><h4 style="color:%s">%s</h4><div class="small">%s</div></div>' % x for x in [
     ('#1FA796', '#13806F', '학생부교과전형', '<b>교과 성적</b> 중심 · 일부 대학은 수능 최저, 교과 역량, 면접 반영')
    ,('#3194E0', '#1F6FB0', '학생부종합전형', '<b>교과 역량 + 교과 기반 교과 외 활동</b>을 종합 평가 · 일부 수능 최저, 면접')
    ,('#EE9A2E', '#B86E10', '논술전형', '<b>논술 역량</b> 중심 · 교과 역량, 일부 수능 최저 반영')
    ,('#7A68D9', '#5443B0', '정시(수능 위주)', '<b>수능 성적</b> 중심 · 일부 대학은 교과 역량 반영')]) + '</div>'
  '<div class="box tint mt2 small" style="padding:3mm 4mm"><b>※ 수능 최저학력기준이란?</b> 대학이 수시 합격자를 가리기 위해 요구하는 <b>최소한의 수능 등급 기준</b>이에요. '
  '수능 최저를 적용하는 대학에 지원했다면, 이 기준을 넘지 못할 경우 불합격 처리돼요.</div>' +
  '<div class="mt3">' + talk('지금 전형을 정할 필요는 없어! 다만 <b>고1 첫 학기 내신부터</b> 대입에 들어간다는 것, 그리고 수업 시간의 모습이 <b>학생부</b>에 남는다는 것만 기억하자.', w=26) + '</div>' +
  src('<b>자료</b> : 한국대학교육협의회 대입정보포털 ‘대학어디가’ · 전북특별자치도교육청 진로연계교육 자료집(2025) 재구성'), pid='v_univ')

g9 = [4, 7, 12, 17, 20, 17, 12, 7, 4]
cum = [sum(g9[:i + 1]) for i in range(9)]
bars = ''.join('<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:1mm">'
               '<span class="tiny" style="font-weight:700">%d%%</span><div style="width:100%%;height:%smm;background:%s;border-radius:1.5mm 1.5mm 0 0"></div>'
               '<span style="font-family:Jua;font-size:10.5pt">%d등급</span><span class="tiny muted">누적 %d</span></div>' % (p, p * 1.5, '#3194E0' if i < 4 else ('#8FC3EE' if i == 4 else '#C9E2F7'), i + 1, c)
               for i, (p, c) in enumerate(zip(g9, cum)))
rec = [('교과활동', '세부능력 및 특기사항 과목당 500자', '방과후학교 활동(수강) 내용 미기재 · 영재·발명교육 실적 대입 미반영'),
       ('행동특성 및 종합의견', '연간 500자', ''),
       ('자율·자치활동', '연간 500자', ''),
       ('동아리활동', '연간 500자', '자율동아리 대입 미반영 · 청소년단체 활동 미기재 · 소논문 기재 금지'),
       ('봉사활동', '특기사항 미기재', '2025학년도 1학년부터 동아리활동에 포함 · 개인 봉사 실적 대입 미반영(학교 교육계획에 따라 교사가 지도한 실적은 반영)'),
       ('진로활동', '연간 700자', '진로 희망 분야 대입 미반영'),
       ('수상경력 · 독서활동', '대입 미반영', '')]
P(5, '<div class="kicker">1. 대입 미리 보기</div>' +
  qa('대학수학능력시험, 왜 중요한가요?') +
  '<div class="card" style="padding:3mm 4mm"><div style="display:flex;justify-content:space-between;align-items:baseline"><h4>수능 등급별 비율 <span class="tiny muted">(상대평가 과목)</span></h4><span class="tiny muted">2028학년도 수능도 9등급 체제 유지</span></div>'
  '<div style="display:flex;gap:1.6mm;align-items:flex-end;height:44mm">' + bars + '</div></div>'
  '<p class="small mt1">수능 출제 과목과 시험 시간은 <b>{{iii_csat}}쪽</b>에서 확인할 수 있어요. 수능 성적은 정시의 핵심이고, 수시에서도 <b>수능 최저</b>로 쓰여요.</p>' +
  '<div class="mt2">' + qa('학교생활기록부, 왜 중요한가요?') + '</div>' +
  '<table class="t small compact"><tr><th style="width:22%">항목</th><th style="width:25%">기재 분량</th><th>알아둘 점</th></tr>' +
  ''.join('<tr><td class="h">%s</td><td class="center">%s</td><td class="tiny">%s</td></tr>' % r for r in rec) + '</table>'
  '<h4 class="mt2" style="font-family:Jua;color:var(--pd);font-size:12pt">학생부종합전형의 공통 평가 요소</h4>'
  '<div class="grid g3 mt1" style="gap:2.5mm">' + ''.join(
    '<div style="background:%s;border-radius:3.5mm;padding:2.6mm 3.2mm"><b style="font-family:Jua;font-size:12pt">%s</b><div class="tiny" style="margin:.6mm 0 1mm">%s</div><div class="small">%s</div></div>' % x for x in [
     ('#E2F0FC', '학업 역량', '학업성취도 · 학업태도 · 탐구력', '대학 교육을 충실히 이수하는 데 필요한 수학 능력'),
     ('#DDF4F0', '진로 역량', '전공(계열) 관련 교과 이수 노력 · 교과 성취도 · 진로 탐색 활동과 경험', '자신의 진로와 전공(계열)에 관한 탐색 노력과 준비 정도'),
     ('#FFF1DC', '공동체 역량', '협업과 소통 능력 · 나눔과 배려 · 성실성과 규칙 준수 · 리더십', '공동체의 일원으로서 갖춰야 할 바람직한 사고와 행동')]) + '</div>' +
  src('<b>자료</b> : 교육부(2024), 「학교생활기록부 기재요령」 · 건국대·경희대·연세대·중앙대·한국외대(2022), 「학생부종합전형 공통 평가요소 및 평가항목」 재구성 · 세부 기준은 해마다 바뀔 수 있어요'), pid='v_univ2')

fields = [('인문계열', '📖', '모든 학문의 근본이 되는 인문학을 연구해요.', '국어국문 · 영어영문 · 독어독문 · 문예창작 · 문헌정보 · 사학 · 철학 · 심리 · 언어학 · 종교학'),
          ('사회계열', '⚖️', '사회의 여러 현상을 과학적·체계적으로 연구해요.', '경영 · 경제 · 경찰행정 · 광고홍보 · 국제 · 법학 · 사회복지 · 세무회계 · 신문방송 · 행정 · 호텔관광경영'),
          ('교육계열', '🏫', '교사와 교육 지도자, 교육연구자를 길러요.', '교육학 · 국어교육 · 수학교육 · 영어교육 · 유아교육 · 초등교육 · 특수교육 · 체육교육'),
          ('자연계열', '🧪', '자연 현상의 기본 원리를 탐구하고 새 법칙을 연구해요.', '물리 · 화학 · 생명과학 · 수학 · 통계 · 지구과학 · 천문기상 · 식품영양 · 농업 · 의류'),
          ('공학계열', '🛠️', '생활과 산업에 쓰이는 기술을 개발하는 인재를 길러요.', '건축 · 기계 · 전기전자 · 컴퓨터 · 소프트웨어 · 화학공학 · 신소재 · 산업공학 · 환경공학 · 항공'),
          ('의약계열', '💊', '질병의 예방·진단·치료로 의료복지에 기여해요.', '간호 · 물리치료 · 방사선 · 약학 · 의학 · 치의학 · 한의학 · 임상병리 · 작업치료 · 응급구조'),
          ('예체능계열', '🎨', '전문 예술인과 체육인을 길러요.', '공예 · 디자인 · 미술 · 음악 · 무용 · 연극영화 · 실용음악 · 애니메이션 · 체육 · 뷰티아트')]
P(5, '<div class="kicker">1. 대입 미리 보기</div>' +
  qa('대학에는 어떤 계열과 학과가 있나요?') +
  ''.join('<div style="display:flex;gap:3mm;align-items:center;padding:1.3mm 0;border-bottom:1.2px dashed var(--line)">'
          '<div style="flex:none;width:21mm;text-align:center;background:var(--pl);border-radius:3mm;padding:1.4mm 0"><div style="font-size:14pt">%s</div><b class="small" style="color:var(--pd)">%s</b></div>'
          '<div><div class="small" style="font-weight:700;color:#C4521F">%s</div><div class="tiny">%s 등</div></div></div>' % (e, n, d, m) for n, e, d, m in fields) +
  act('이야기해 보기', '내가 희망하는 계열·학과, 그리고 대학을 고른 이유를 이야기해 봐요.',
      fieldrow('희망 계열 · 학과', 9) + fieldrow('희망 대학', 9) + fieldrow('그렇게 고른 이유', 9)) +
  '<div class="box tint mt2" style="display:flex;gap:4mm;align-items:center;padding:3mm 4mm"><div style="flex:1"><h4>대학 진학 ‘알짜 정보’는 여기에서!</h4><div class="tiny">대학·학과 정보와 전형 자료, 나에게 맞는 전공 찾기를 할 수 있어요.</div></div>'
  '<div class="qrrow" style="flex:none;gap:4mm">' + qr(NV + '1B8kH', '대학어디가', 15) + qr(NV + '1B8mr', '커리어넷', 15) + qr(NV + '1B8n0', '메이저맵', 15) + '</div></div>' +
  src('<b>자료</b> : 커리어넷 학과정보 · 대학어디가 계열 분류 재구성 (학과 이름은 대학마다 조금씩 달라요)'), pid='v_univ3')

# ---------- 2. 취업 미리 보기 ----------
P(5, sec('2', '취업 미리 보기', '직업계고에 가면 졸업 후 어떤 길이 열릴까요? ‘선취업 후진학’의 길도 알아봐요.') +
  qa('직업계고(특성화고·마이스터고)는 무엇이며, 어떤 학생에게 맞을까요?') +
  '<table class="t small"><tr><th style="width:18%">특성화고</th><td>특정 분야의 인재 양성을 목적으로, 현장 실습 등 <b>체험 위주의 교육</b>을 전문적으로 하는 학교</td></tr>'
  '<tr><th>마이스터고</th><td>유망 분야의 특화된 <b>산업 수요와 연계</b>해 예비 마이스터를 기르는 특수목적고</td></tr>'
  '<tr><th>특징</th><td>현장 중심 학과 개편으로 전문 인력 양성 · 실습·체험 중심 교육 · 정부 부처·산업체·대학 연계 교육</td></tr></table>'
  '<div class="grid g4 mt2" style="gap:2.5mm">' + ''.join('<div style="background:%s;border-radius:3.5mm;padding:2.6mm 3mm;text-align:center" class="small"><div style="font-size:15pt">%s</div>%s</div>' % x for x in [
     ('#FFEDEB', '🌱', '특정 분야에 <b>소질과 적성</b>이 있는 학생'), ('#DDF4F0', '💼', '졸업 후 <b>먼저 취업</b>하고 싶은 학생'),
     ('#E2F0FC', '🧭', '내 적성에 맞는 <b>진로를 개척</b>하고 싶은 학생'), ('#FFF1DC', '🏅', '<b>전문 기술인, 명인·명장</b>이 되고 싶은 학생')]) + '</div>' +
  act('발표해 보기', '나의 장점과 특기, 희망하는 직업(군)을 발표해 봐요.', fieldrow('나의 장점과 특기') + fieldrow('') + fieldrow('희망하는 직업(군)')) +
  '<div class="mt2">' + qa('직업기초능력평가, 왜 중요한가요?') + '</div>'
  '<div class="grid g2" style="gap:3mm;align-items:start"><table class="t small compact"><tr><th style="width:24%">정의</th><td>직무 상황에서 지식을 활용해 <b>‘직무를 수행할 수 있는가’</b>를 평가하는 제도</td></tr>'
  '<tr><th>대상</th><td>직업계고 3학년 (1학년은 자가진단)</td></tr><tr><th>방법</th><td>인터넷 또는 인트라넷 평가</td></tr>'
  '<tr><th>결과 활용</th><td>학교생활기록부 기재 · 5개 영역별 1~5등급 인증서 · 고졸 채용에 참고 자료로 활용</td></tr></table>'
  '<table class="t c small compact"><tr><th>교시</th><th>평가 항목</th><th>문항 / 시간</th></tr>' +
  ''.join('<tr><td>%d교시</td><td>%s</td><td>%s</td></tr>' % (i + 1, a, b) for i, (a, b) in enumerate([('의사소통 국어', '50문항 / 50분'), ('의사소통 영어', '50문항 / 50분'), ('수리 활용', '50문항 / 50분'), ('문제 해결', '32문항 / 50분'), ('직무 적응', '160문항 / 40분')])) +
  '</table></div>' +
  src('<b>자료</b> : 교육부·한국직업능력연구원 직업기초능력평가 안내 · 전북특별자치도교육청 진로연계교육 자료집(2025) 재구성'), pid='v_job')

flowsvg = ('<svg viewBox="0 0 176 62" width="100%" style="font-family:Pretendard">'
  '<circle cx="15" cy="20" r="13" fill="#FFF1DC" stroke="#EE9A2E"/><text x="15" y="18" text-anchor="middle" font-size="3.4" font-weight="700" fill="#B86E10">특성화고</text><text x="15" y="22.5" text-anchor="middle" font-size="3.4" font-weight="700" fill="#B86E10">마이스터고</text>'
  '<path d="M30 20h8" stroke="#EE9A2E" stroke-width="1.2" marker-end="url(#ar)"/>'
  '<defs><marker id="ar" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0L6 3L0 6z" fill="#EE9A2E"/></marker></defs>'
  '<rect x="40" y="6" width="94" height="28" rx="4" fill="#EAF4FD"/><text x="87" y="12" text-anchor="middle" font-size="3.8" font-weight="700" fill="#1F6FB0">취업</text>'
  + ''.join('<rect x="%d" y="16" width="24" height="10" rx="2.5" fill="#3194E0"/><text x="%d" y="22.4" text-anchor="middle" font-size="3.4" fill="#fff" font-weight="700">%s</text>' % (44 + i * 30, 56 + i * 30, t) for i, t in enumerate(['취업', '군 복무', '취업 복귀'])) +
  '<path d="M68 21h5M98 21h5" stroke="#1F6FB0" stroke-width="1" marker-end="url(#ar)"/>'
  '<path d="M136 20h8" stroke="#EE9A2E" stroke-width="1.2" marker-end="url(#ar)"/>'
  '<circle cx="160" cy="20" r="14" fill="#FFEDEB" stroke="#EE6F73"/><text x="160" y="17" text-anchor="middle" font-size="3.2" font-weight="700" fill="#C9474C">실력과 인성을</text><text x="160" y="21.5" text-anchor="middle" font-size="3.2" font-weight="700" fill="#C9474C">갖춘 숙련</text><text x="160" y="26" text-anchor="middle" font-size="3.2" font-weight="700" fill="#C9474C">인재</text>'
  '<rect x="40" y="38" width="94" height="22" rx="4" fill="#F1EEFA"/><text x="87" y="44" text-anchor="middle" font-size="3.6" font-weight="700" fill="#5443B0">일하면서 학업을 이어가는 후학습</text>'
  + ''.join('<rect x="%d" y="47" width="21" height="9" rx="2.5" fill="#fff" stroke="#9A8CE6"/><text x="%.1f" y="52.8" text-anchor="middle" font-size="3" fill="#5443B0" font-weight="700">%s</text>' % (43 + i * 23, 53.5 + i * 23, t) for i, t in enumerate(['재직자 전형', '계약학과', '사내대학', '방송통신대'])) +
  '<path d="M87 34v4" stroke="#7A68D9" stroke-width="1" stroke-dasharray="1 1"/>'
  '<text x="2" y="44" font-size="2.9" fill="#555">· 현장 중심 실무 교육</text><text x="2" y="48.5" font-size="2.9" fill="#555">· 직무 능력·취업 역량 강화</text><text x="2" y="53" font-size="2.9" fill="#555">· 바른 인성과 직업의식</text>'
  '<text x="146" y="44" font-size="2.9" fill="#555">· 최고기술자(CTO)</text><text x="146" y="48.5" font-size="2.9" fill="#555">· 기술 전수자</text><text x="146" y="53" font-size="2.9" fill="#555">· 창업 · 경영자(CEO)</text></svg>')
mand = '<table style="border-collapse:collapse;width:100%;table-layout:fixed">' + ''.join(
    '<tr>' + ''.join('<td style="border:%s;height:11.6mm;background:%s"></td>' % (
        '1px solid #CFC8E0',
        ('#FFE08A' if (r, c) == (4, 4) else ('#FDE7C4' if (r % 3 == 1 and c % 3 == 1) or (3 <= r <= 5 and 3 <= c <= 5) else '#fff')))
        for c in range(9)) + '</tr>' for r in range(9)) + '</table>'
mand = mand.replace('<td style="border:1px solid #CFC8E0;height:11.6mm;background:#FFE08A"></td>', '<td style="border:1px solid #CFC8E0;height:11.6mm;background:#FFE08A;font-family:Jua;font-size:8pt;text-align:center;color:#8A5A00">최종<br>목표</td>', 1)
P(5, '<div class="kicker">2. 취업 미리 보기</div>' +
  qa('직업계고 학생들은 졸업 후 진로를 어떻게 만들어 가나요?') +
  '<div class="card" style="padding:2.5mm 3.5mm"><h4>선취업 후진학 — 먼저 일하고, 배움은 계속!</h4>' + flowsvg +
  '<div class="tiny muted">취업 후 4년 입영 연기가 가능한 특기병 근무, 기술·기능인 국비 유학(연수) 등 혜택도 있어요. 혜택: 전문 기술 · 현장 실습 · 해외 연수 · 수업료 면제</div></div>' +
  act('작성해 보기', '직업계고를 졸업한 ‘나’의 선취업·후학습 계획표를 만들어 봐요. <span class="tiny muted">— 만다라트 활용</span>',
      '<div class="grid mt1" style="grid-template-columns:1fr 46mm;gap:4mm;align-items:start">' + mand +
      '<div class="small"><b>만다라트 만드는 법</b><ol style="padding-left:4.5mm;margin:1mm 0;line-height:1.55"><li>한가운데 칸에 <b>최종 목표</b>를 써요.</li><li>둘레 8칸에 목표를 이루기 위한 <b>세부 목표</b> 8개를 써요.</li><li>세부 목표를 바깥 8개 블록의 가운데(주황 칸)에 옮겨 적어요.</li><li>각 세부 목표마다 <b>실천 행동</b> 8개를 채워요.</li></ol>'
      '<div class="tiny muted">야구 선수 오타니 쇼헤이가 고교 1학년 때 ‘8구단 드래프트 1순위’를 목표로 만든 계획표로 유명해요.</div>'
      '<div class="qrrow mt1">' + qr(NV + '1BetG', '만다라트 계획표', 15) + '</div></div></div>') +
  src('<b>자료</b> : 교육부 ‘선취업 후진학’ 정책 안내 · 전북특별자치도교육청 진로연계교육 자료집(2025) 재구성'), pid='v_job2')

tips = ['꿈의 직장 <b>공식 웹사이트</b>를 활용해요.', '주요 채용 사이트에서 <b>채용 정보</b>를 파악하고 활용해요.', '꿈의 직장에서 나에게 맞는 <b>직무</b>를 신중하게 골라요.',
        '고른 직무에 필요한 역량을 꾸준히 키워요. <span class="tiny">(자격증 취득, 경험 쌓기)</span>', '꿈의 직장을 깊이 이해하고 면접에 임해요. <span class="tiny">(뉴스·자료 참고)</span>',
        '면접 연습으로 자신감을 높이고, 나의 강점을 잘 보여 줄 수 있게 준비해요.', '강점과 경험이 드러나는 <b>자기소개서와 이력서</b>를 써요.']
P(5, '<div class="kicker">2. 취업 미리 보기</div>' +
  qa('꿈의 직장 생활, 취업을 위한 꿀팁은?') +
  '<div class="grid g2" style="gap:4mm;align-items:start"><div>' + ''.join(
    '<div style="display:flex;gap:2.5mm;align-items:flex-start;margin-bottom:2mm"><span class="num-badge" style="flex:none">%d</span><span class="small">%s</span></div>' % (i + 1, t) for i, t in enumerate(tips)) + '</div>'
  '<div>' + talk('취업도 <b>정보 싸움</b>이야! 관심 있는 회사를 하나 정해서 홈페이지부터 구경해 봐.', w=24, fill=True) +
  '<div class="box tint mt2" style="padding:3mm 4mm"><h4>직업계고 ‘알짜 정보’는 여기에서!</h4><div class="qrrow" style="gap:4mm;justify-content:center">' +
  qr(NV + '1B8nr', '스카우트', 15) + qr(NV + '1B8nD', '하이파이브', 15) + qr(NV + '1B8nZ', 'Teenup', 15) + '</div></div></div></div>' +
  act('생각해 보기', '나의 <b>꿈의 직장</b>은 어디인가요? 그곳에 들어가기 위한 나만의 <b>필승 전략</b>은?',
      fieldrow('꿈의 직장', 15) + fieldrow('나만의 필승 전략', 15) + ''.join(fieldrow('', 15) for _ in range(4))) +
  src('<b>자료</b> : 전북특별자치도교육청 진로연계교육 자료집(2025) 재구성'), pid='v_job3')

# ---------- 3. 슬기로운 중3 생활 ----------
merit = ['목표 설정과 방향성', '시간 관리 향상', '학습 계획이 분명해짐', '진행 상황 점검·피드백', '스트레스와 부담 완화', '동기 부여·꾸준한 학습 습관', '장기 목표 달성', '자기 관리 능력 향상']
day_col = ''.join('<div style="border:1.6px solid var(--line);border-radius:3mm;overflow:hidden;background:#fff">'
    '<div style="background:var(--pc);color:#fff;font-family:Jua;font-size:10.5pt;padding:.8mm 2mm;display:flex;justify-content:space-between"><span>%s요일</span><span class="tiny">&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;</span></div>'
    '<table style="width:100%%;border-collapse:collapse" class="tiny"><tr style="background:var(--pl)"><th style="width:26%%;padding:.5mm">과목</th><th>할 일</th><th style="width:16%%">✔</th></tr>%s</table>'
    '<div class="tiny" style="padding:.8mm 2mm;border-top:1px solid var(--line);display:flex;justify-content:space-between"><span>목표 &nbsp;&nbsp;h</span><span>실제 &nbsp;&nbsp;h</span><span>😊😐😣</span></div></div>' % (d,
    ''.join('<tr><td style="border-top:1px solid #EEE;height:6.2mm"></td><td style="border-top:1px solid #EEE;border-left:1px solid #EEE"></td><td style="border-top:1px solid #EEE;border-left:1px solid #EEE"></td></tr>' for _ in range(7)))
    for d in '월화수목금토')
P(5, sec('3', '슬기로운 중3 생활', '알아 두면 쓸모 있는 중3 생활, ‘알쓸중생’! 내 삶의 나침반이 되어 줄 네 가지를 소개해요.') +
  '<div class="tipflag">나침반 1 · ‘나’를 세우는 스터디 플래너</div>'
  '<div class="grid" style="grid-template-columns:62mm 1fr;gap:4mm"><div class="card" style="padding:3mm 3.5mm"><h4>스터디 플래너를 쓰면 좋은 점</h4>' +
  ''.join('<div class="small" style="padding:.7mm 0;border-bottom:1px dashed var(--line)"><b style="color:var(--pc)">%d</b> %s</div>' % (i + 1, m) for i, m in enumerate(merit)) + '</div>'
  '<div class="box tint small" style="padding:3mm 4mm;line-height:1.6"><h4>스터디 플래너 작성 꿀팁!</h4>'
  '<b>첫째,</b> 나만의 <b>목표</b>를 정확하게 세워요. ‘이번 학기 수학 시험 95점 이상’ 같은 큰 목표와 ‘오늘까지 수학 문제 100개 풀기’ 같은 세부 목표를 함께!<br>'
  '<b>둘째,</b> 목표를 이루기 위해 <b>시간을 알맞게 나눠요.</b> 하루·주간·월간 단위로 과목별 시간을 정하면 균형 잡힌 공부를 할 수 있어요.<br>'
  '<b>셋째,</b> 해야 할 일의 <b>우선순위</b>를 정해요. 처음부터 너무 큰 목표는 아닌지 점검하고, 할 수 있는 만큼 계획해 꾸준히!</div></div>' +
  act('작성해 보기', '‘한 주’의 시작! 꿀팁을 참고해 나의 주간 스터디 플래너를 써 봐요.', '<div class="grid g3 mt1" style="gap:2.5mm">' + day_col + '</div>') +
  src('<b>자료</b> : 전북특별자치도교육청 진로연계교육 자료집(2025) 재구성'), pid='v_life')

P(5, '<div class="kicker">3. 슬기로운 중3 생활</div>' +
  '<div class="tipflag">나침반 2 · ‘나’를 깨우는 독서</div>'
  '<div class="grid" style="grid-template-columns:52mm 1fr;gap:4mm;align-items:center">'
  '<div style="background:linear-gradient(160deg,#E8D7B8,#CDB58C);border-radius:2mm 4mm 4mm 2mm;height:58mm;padding:5mm 4mm;box-shadow:3px 4px 0 #B39C73;display:flex;flex-direction:column;justify-content:space-between">'
  '<div class="tiny" style="color:#6B5432">추천 도서</div><div style="font-family:GowunBatang;font-weight:700;font-size:17pt;color:#4A3720;line-height:1.3">초역<br>부처의 말</div><div class="tiny" style="color:#6B5432">코이케 류노스케 엮음</div></div>'
  '<div><div style="font-family:GowunBatang;font-weight:700;font-size:15pt;color:var(--pd);line-height:1.6">“현재를 소중히 여기고,<br>스스로를 믿으라.”</div>'
  '<p class="small mt1">남과 비교하며 흔들리는 마음을 다독이고, 지금 이 순간에 집중하는 법을 짧은 글로 전해 주는 책이에요. 하루 한 쪽씩 천천히 읽어 보세요.</p></div></div>' +
  act('이야기해 보기', '나에게 큰 감동과 지혜를 준 <b>‘한 권의 책’</b>을 친구에게 추천해 봐요.', fieldrow('고른 책') + fieldrow('지은이') + fieldrow('추천하는 이유') + fieldrow('') + fieldrow('')) +
  '<div class="tipflag mt3">나침반 3 · ‘나’를 위로해 주는 노래</div>'
  '<div class="grid g2" style="gap:4mm">' + ''.join(
    '<div class="card" style="display:flex;gap:3mm;align-items:center;padding:3mm 4mm"><div style="flex:1"><div class="tiny muted">%s</div><div style="font-family:Jua;font-size:14pt;color:var(--pd)">「%s」</div><div class="small mt1">%s</div></div>%s</div>' % (a, t, d, qr(NV + u, '노래 듣기', 15))
    for a, t, d, u in [('옥상달빛', '수고했어, 오늘도', '아무도 알아주지 않는 하루 끝에 “수고했어”라고 건네는 다정한 응원', '1B3FS'),
                       ('황가람', '나는 반딧불', '별인 줄 알았던 내가 작은 반딧불이어도 괜찮다고, 스스로를 빛내는 노래', '1B3GG')]) + '</div>' +
  act('이야기해 보기', '두 노래를 듣고 공감 가는 가사를 이야기해 봐요. 그리고 <b>지금 내 마음을 표현하는 노랫말</b>을 지어 봐요.',
      '<div class="tiny muted mt1">공감 : 남의 감정, 의견, 주장에 대하여 자기도 그렇다고 느끼는 것</div>' + wlines(30)) +
  src('<b>자료</b> : 코이케 류노스케 엮음, 「초역 부처의 말」 · 노래 가사는 저작권 보호를 위해 QR코드로 감상하도록 했어요'), pid='v_life2')

P(5, '<div class="kicker">3. 슬기로운 중3 생활</div>' +
  '<div class="tipflag">나침반 4 · ‘나’에게 힘을 주는 영화 속 명대사</div>'
  '<div class="grid" style="grid-template-columns:1fr 40mm;gap:4mm;align-items:center"><div class="small">영화 <b style="color:#E0403F">「리바운드」</b>(2023)는 해체 직전의 고등학교 농구부가 단 여섯 명으로 전국 대회에 도전한 실화를 그렸어요.<br>'
  '<b>리바운드</b> : 실수와 실패를 만회하려 다시 한번 기회를 얻는 것. 실패를 성공으로 바꿀 수 있는 기술!</div>' + qr(NV + '1B3hH', '리바운드 명대사', 17) + '</div>'
  '<div class="box line mt2" style="text-align:center;font-family:GowunBatang;font-weight:700;line-height:1.9;padding:4mm">'
  '“<span class="hl">명심해라. 농구는 끝나도 인생은 계속된다.</span>”<br>'
  '“농구를 하다 보면 슛 쏴도 안 들어갈 때가 있다. 근데 그 순간, <span class="hl">노력에 따라 다시 기회가 생긴다.</span> 그걸 뭐라고 하노?” “리바운드.”<br>'
  '“<span class="hl">오늘을 즐기자. 미련 없이, 후회 없이.</span>”</div>' +
  act('활동해 보기', '영화 속 명대사처럼 나에게 힘이 되고 동기를 북돋는 <b>좌우명</b>을 만들어 봐요.',
      '<div class="tiny muted mt1">좌우명(座右銘) : 늘 자리 옆에 갖추어 두고 가르침으로 삼는 말이나 문구</div>' +
      ''.join('<div style="display:flex;margin-top:2.5mm;border:1.6px solid var(--line);border-radius:3mm;overflow:hidden">'
              '<div style="flex:none;width:30mm;background:var(--pc);color:#fff;font-family:Jua;font-size:12pt;display:grid;place-items:center">나의 좌우명 %d</div>'
              '<div style="flex:1"><div style="height:13mm;border-bottom:1.4px dashed var(--line);display:flex;align-items:center;padding-left:3mm;font-family:NanumPen;font-size:15pt;color:#bbb">“</div>'
              '<div style="height:16mm;padding:1.5mm 3mm" class="tiny muted">고른 이유 :</div></div></div>' % (i + 1) for i in range(3))) +
  '<div class="mt2">' + talk('세 개 중 제일 마음에 드는 좌우명을 <b>책상 앞에</b> 붙여 두자!', w=22, side='l', fill=True) + '</div>' +
  src('<b>자료</b> : 영화 「리바운드」(장항준 감독, 2023) 대사 인용'), pid='v_life3')
