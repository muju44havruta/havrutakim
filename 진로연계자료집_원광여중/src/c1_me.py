# -*- coding: utf-8 -*-
# Ⅰ. '나' 알아보기
def divider(part, roman, title, intro, items, pid):
    toc = ''.join('<div><span>%d</span>%s<em>{{%s}}쪽</em></div>' % (i + 1, t, r) for i, (t, r) in enumerate(items))
    P(part, '<div class="big">%s</div><div class="inner"><span class="pno">PART %s</span><h1>%s</h1>'
             '<div class="intro">%s</div><div class="toc">%s</div></div>' % ('0%d' % part, roman, title, intro, toc),
      kind='divider', pid=pid)

divider(1, 'Ⅰ', '‘나’ 알아보기',
 '내가 앞으로 나아가야 할 삶의 방향을 <b>진로(進路)</b>라고 합니다.<br>'
 '나의 진로를 정하려면 지금 무엇부터 시작해야 할까요? 어떻게 공부하고 어떤 정보를 골라야 후회가 없을까요?<br>'
 '이 물음에 정해진 정답은 없지만, 누구나 <span class="hl">자신만의 답</span>을 가지고 있어요. '
 '지금의 나를 찬찬히 돌아보며 나만의 답을 찾아봅시다.',
 [('중3 진로 결정의 과정', 'i_flow'), ('나에게 묻다 · 20문 20답', 'i_ask'), ('나를 설명하다', 'i_explain'),
  ('나, 꿈꾸다', 'i_dream'), ('나, 시작하다 · 진로심리검사', 'i_start'), ('고등학교 선택 Tip', 'i_tip')], 'p1')

# ---------- 중3 진로 결정의 과정 ----------
steps = [
 ('자기 이해', '나는 어떤 사람일까?', '직업적성검사 · 직업가치관검사 · 직업흥미검사'),
 ('진로 탐색', '세상에는 어떤 일이 있을까?', '자아 탐색 도서 읽기 · 진로정보 플랫폼 활용<br>(커리어넷, 전북진로진학센터, 고용24, 진로체험망 꿈길)'),
 ('진로 결정', '나에게 맞는 길은?', '나에게 맞는 진로 정하기 · 관심 있는 직업 세계 이해하기'),
 ('고등학교 탐색', '그 길로 가는 학교는?', '진로에 맞는 고등학교 찾아보기<br>(커리어넷 학교정보, 전북진로진학센터)'),
 ('고등학교 유형 선택', '어떤 유형이 나에게 맞을까?', '일반고 · 직업계고(특성화고, 마이스터고) · 특수목적고(외고, 국제고, 과학고, 예술고, 체육고) · 자율고(자율형 공립고, 자율형 사립고) · 기타(영재학교, 대안학교)'),
 ('고등학교 진학', '지금부터 준비할 것은?', '내신 성적 관리 · 학교생활기록부 관리 · 상급 학교 진학 계획 · 자격증 취득 · 취업 계획'),
]
cols = ['#EE6F73', '#F08A6C', '#EE9A2E', '#1FA796', '#3194E0', '#7A68D9']
fl = ''
for i, (a, b, c) in enumerate(steps):
    fl += ('<div style="display:flex;gap:4mm;align-items:stretch;margin-bottom:%smm">'
           '<div style="flex:none;width:40mm;background:%s;color:#fff;border-radius:4mm;padding:3mm 3.5mm;position:relative">'
           '<div style="font-family:Jua;font-size:10pt;opacity:.85">STEP %d</div><div style="font-family:Jua;font-size:15pt;line-height:1.2">%s</div></div>'
           '<div style="flex:1;background:#fff;border:1.6px solid var(--line);border-radius:4mm;padding:2.6mm 4mm;border-left:2mm solid %s">'
           '<div class="pen" style="color:%s">%s</div><div class="small">%s</div></div></div>') % (
        3.2 if i < 5 else 0, cols[i], i + 1, a, cols[i], cols[i], b, c)
P(1, sec('1', '중3 진로 결정의 과정', '나를 아는 것에서 시작해 고등학교 진학까지, 여섯 걸음으로 정리해 볼까요?') +
  '<div style="position:relative">' + fl + '</div>' +
  '<div class="box tint mt2" style="display:flex;gap:4mm;align-items:center"><div style="flex:1"><h4>진로 정보는 여기에서!</h4>'
  '<div class="small">QR코드로 접속해 진로심리검사, 직업·학과 정보, 체험처를 찾아보세요. '
  '이 책의 <b>‘4. 나, 시작하다’</b>({{i_start}}쪽)에서 검사 결과를 정리합니다.</div></div>'
  '<div class="qrrow" style="flex:none;gap:5mm">' + qr('https://www.career.go.kr', '커리어넷', 17) + qr('https://www.work24.go.kr', '고용24', 17) +
  qr('https://www.ggoomgil.go.kr', '진로체험망 꿈길', 17) + '</div></div>', pid='i_flow')

# ---------- 1. 나에게 묻다 ----------
qs = ['최근 관심사는 무엇인가요?', '나는 누구와 함께 있을 때 행복한가요?', '상상만 해도 즐거운 일은 무엇인가요?',
 '상상만 해도 즐거운 곳은 어디인가요?', '내가 남들보다 잘할 수 있는 일은 무엇인가요?', '누가 시키지 않았는데도 열정적으로 해낸 일은 무엇인가요?',
 '오랫동안 집중해도 지루하지 않고 즐거운 일은 무엇인가요?', '쉬는 날 즐겁게 할 수 있는 일은 무엇인가요?', '가족 중 누구에게 가장 많은 영향을 받았나요?',
 '롤모델로 삼고 있는 사람은 누구인가요? 그 이유는 무엇인가요?', '어떤 일에 도전해 보고 싶나요?', '내가 원하는 삶은 어떤 모습일까요?',
 '어떤 분야에서 사회에 기여하고 싶나요?', '어떤 분야에서 사람들에게 영감과 용기를 줄 수 있을까요?', '다른 사람의 삶에 좋은 변화를 준 적이 있나요? 그때 어떤 기분과 생각이 들었나요?',
 '내가 원하는 삶은 사회에 어떤 영향을 끼칠 수 있을까요?', '생계가 해결되어도 계속하고 싶은 일은 무엇인가요?', '인생의 마지막에는 어떤 일을 하고 싶나요?']
def qcards(items, start):
    h = '<div class="grid g2" style="gap:3mm">'
    for i, t in enumerate(items):
        h += ('<div class="card" style="padding:2.6mm 3.4mm 2mm"><div style="display:flex;gap:2mm;font-weight:700;font-size:9.6pt;line-height:1.4;min-height:9.5mm">'
              '<span class="num-badge" style="flex:none;width:6mm;height:6mm;font-size:9.5pt">%d</span><span>%s</span></div>'
              '<div class="write"></div><div class="write"></div></div>') % (start + i, t)
    return h + '</div>'
P(1, sec('1', '나에게 묻다', '내 안의 답을 찾아가는 <b>20문 20답</b> — 취미, 적성, 학교생활에 관한 질문에 스스로 묻고 답하며, 내가 하고 싶은 일과 내가 만들고 싶은 세상을 연결해 봅니다.') +
  qcards(qs[:10], 1), pid='i_ask')
P(1, qcards(qs[10:], 11) +
  '<div class="box line mt2" style="padding:4mm 5mm"><div class="grid" style="gap:2mm;font-size:11pt;font-weight:600">'
  '<div><span class="num-badge" style="width:6mm;height:6mm;font-size:9.5pt">19</span> &nbsp;내가 만들어 가고 싶은 나의 세상은 <span class="blank" style="min-width:70mm"></span> 곳입니다.</div>'
  '<div><span class="num-badge" style="width:6mm;height:6mm;font-size:9.5pt">20</span> &nbsp;나는 그 세상에서 <span class="blank" style="min-width:78mm"></span> 살고 싶습니다.</div></div></div>'
  '<div class="grid mt3" style="grid-template-columns:1fr 1.3fr;gap:5mm;align-items:center">' + talk('20개 답 가운데<br>가장 마음에 드는 답에<br>★표를 해 볼까?', 'pencil_girl', 24, 'l', True) +
  '<div class="box tint"><h4>내가 고른 ★ 답과 그 까닭</h4><div class="write"></div><div class="write"></div><div class="write"></div></div></div>')

# ---------- 2. 나를 설명하다 ----------
ex = ['중학교 생활 중 가장 기억에 남는 활동은?', '중학교에 와서 주변 사람들에게 ‘잘한다’는 이야기를 들은 재능은?',
      '중학교 졸업 전까지 꼭 해 보고 싶은 일은?', '중학교에 다니면서 확실한 꿈이나 비전이 생겼나요?',
      '나와 어울리는 친구들의 공통적인 특징은?', '학업에 대한 나의 관심은 어느 정도인가요?',
      '내가 가장 존경하는 인물은 누구인가요?', '중학교 생활 중 가장 성취감을 느꼈던 경험은?']
P(1, sec('2', '나를 설명하다', '그 시간, 그 사건들이 나에게 준 영향 — 기억에 남는 일들을 떠올리며 나를 객관적으로 바라보고, 그 속에서 나의 <b>성격 · 흥미 · 능력 · 가치관</b>을 알아봅니다.') +
  qcards(ex, 1) +
  '<div class="mt2">' + talk('작은 일이라도 괜찮아!<br>그때 내 마음이 어땠는지도 함께 적어 보자.', 'guide_girl', 24, 'l', True) + '</div>', pid='i_explain')

def puzzle(title, labels, cset):
    # 2x2 퍼즐 조각
    pos = [(0, 0), (1, 0), (0, 1), (1, 1)]
    g = ''
    for (x, y), lb, c in zip(pos, labels, cset):
        g += '<rect x="%d" y="%d" width="88" height="62" fill="%s"/>' % (x * 88, y * 62, c)
        g += '<text x="%d" y="%d" font-family="Jua" font-size="7.5" fill="#2A2340">%s</text>' % (x * 88 + 8, y * 62 + 13, lb)
        for k in range(4):
            g += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#fff" stroke-width=".7" stroke-dasharray="1.5 2" opacity=".9"/>' % (x * 88 + 8, y * 62 + 24 + k * 9.5, x * 88 + 80, y * 62 + 24 + k * 9.5)
    cut = ('<path d="M88 0 V20 C78 20,78 38,88 38 V82 C98 82,98 100,88 100 V124" stroke="#FFFDF8" stroke-width="3" fill="none"/>'
           '<path d="M0 62 H30 C30 52,48 52,48 62 H128 C128 72,146 72,146 62 H176" stroke="#FFFDF8" stroke-width="3" fill="none"/>')
    return ('<div><div class="sub" style="margin-top:0">%s</div><svg viewBox="-1 -1 178 126" height="88mm" style="display:block;margin:0 auto">'
            '<rect x="-1" y="-1" width="178" height="126" rx="8" fill="none"/><g clip-path="url(#pc)">%s%s</g>'
            '<clipPath id="pc"><rect x="0" y="0" width="176" height="124" rx="7"/></clipPath></svg></div>') % (title, g, cut)
P(1, '<div class="kicker">2. 나를 설명하다</div>' +
  '<h1 class="sec" style="font-size:18pt">나를 이루는 네 조각</h1><p class="lead" style="margin-left:0">내가 보는 나와 친구가 보는 나는 어떻게 같고, 또 다를까요? 조각마다 떠오르는 낱말이나 문장을 적어 보세요.</p>' +
  puzzle('내가 보는 나의 모습', ['성격', '좋아하는 것', '잘하는 것', '중요하게 여기는 것'], ['#FFD6D3', '#FFE7B8', '#CFEFE8', '#E2DCFF']) +
  '<div class="mt2"></div>' +
  puzzle('친구가 보는 나의 모습 <small>(친구에게 부탁해 보세요)</small>', ['성격', '좋아하는 것', '잘하는 것', '중요하게 여기는 것'], ['#FFE3E1', '#FFF0CF', '#DDF4EF', '#ECE8FF']) +
  '<div class="box tint mt2" style="display:flex;gap:3mm;align-items:center"><b style="flex:none">두 퍼즐을 비교해 보니</b><div class="write" style="flex:1"></div></div>')

# ---------- 3. 나, 꿈꾸다 ----------
bl = ''.join('<div style="display:flex;align-items:center;gap:2.5mm;height:8.4mm;border-bottom:1.3px dotted #C9C3D7"><span style="font-family:Jua;color:var(--pc);width:6mm">%02d</span></div>' % (i + 1) for i in range(10))
P(1, sec('3', '나, 꿈꾸다', '크고 작은 바람을 모두 담아 만드는 <b>내 꿈의 목록(버킷리스트)</b> — 미래의 내 모습을 상상하며, 하고 싶은 일과 해야 하는 일을 꿈으로 이어 봅니다.') +
  '<div class="grid" style="grid-template-columns:1.35fr 1fr;gap:5mm">'
  '<div class="box" style="padding:2mm 5mm 3mm"><div class="sub" style="margin-top:2mm">내 꿈의 목록</div>' + bl + '</div>'
  '<div><div class="box tint"><div class="tipflag" style="font-size:11pt">TIP · 이렇게 써 봐요</div><ul class="dot small">'
  '<li><b>구체적으로</b> : “한 달 소득 ○○원 중 △△원 저축하기”처럼</li>'
  '<li><b>긍정적으로</b> : 한계를 두지 말고 이루어질 거라고 상상하기</li>'
  '<li><b>함께 생각하기</b> : 나뿐 아니라 다른 사람과 사회에 미칠 영향도 생각하기</li>'
  '<li><b>솔직하게</b> : 나의 아픔이나 어려움과 관련된 꿈도 적어 보기</li></ul></div>'
  '<div class="mt2">' + talk('“여행 가기”보다<br>“고3 겨울방학에 친구랑<br>제주 올레길 걷기”!', 'pencil_girl', 22, 'l', True) + '</div></div></div>'
  '<div class="sub">최종적으로 이루고 싶은 목적 정해 보기</div>'
  '<div class="box line" style="font-size:11.5pt;font-weight:600;line-height:2.4">나는 <span class="blank" style="min-width:80mm"></span> 해서 / 되어서 /( &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; )<br>'
  '<span class="blank" style="min-width:140mm"></span> 것이다.</div>'
  '<div class="box tint mt1 small"><b>예시</b> &nbsp;재미있는 글을 써서 사람들의 마음을 위로하고 치유하는 작가가 될 것이다. · 범죄나 폭력으로 힘들어하는 이웃을 돕고 사회를 지키는 사람이 될 것이다. · 멋지고 건강한 옷을 만들어 사람들에게 아름다움을 선사할 것이다. · 의료 로봇을 개발해 몸이 불편한 사람들에게 편리함을 주는 사람이 될 것이다.</div>',
  pid='i_dream')

# ---------- 4. 나, 시작하다 ----------
def test_head(name, desc, url, label):
    return ('<div class="box tint" style="display:flex;gap:5mm;align-items:center;padding:3.5mm 5mm"><div style="flex:1"><h4>%s</h4><div class="small">%s</div></div>'
            '<div style="flex:none">%s</div></div>') % (name, desc, qr(url, label, 19))
P(1, sec('4', '나, 시작하다', '내 꿈에 다가가기 위한 한 걸음 — 지금까지 탐색한 내용을 바탕으로 <b>진로심리검사</b>를 하고, 그 결과로 지금 시작할 일의 목록을 만들어 봅니다.') +
  test_head('① 직업적성검사', '직업과 관련된 다양한 능력을 내가 어느 정도 가지고 있는지 스스로 진단해 보는 검사예요. 신체·운동능력, 손재능, 공간지각력, 음악능력, 창의력, 언어능력, 수리·논리력, 자기성찰능력, 대인관계능력, 자연친화력, 예술시각능력, 자기관리능력 등 <b>12개 적성 영역</b>을 살펴보고, 상대적으로 높은 2~3개 영역과 관련 직업을 추천해 줍니다.',
            'https://m.site.naver.com/1Bf4R', '직업적성검사<br>바로가기') +
  '<div class="sub">검사 결과 정리하기 <small>적성 영역 3가지와 관련 직업군</small></div>'
  '<table class="t"><tr><th style="width:34%">나의 적성 영역</th><th>관련 직업군</th></tr>' +
  ''.join('<tr><td style="height:12mm"><span class="pill">%d순위</span></td><td></td></tr>' % i for i in (1, 2, 3)) + '</table>' +
  q('?', '위의 관련 직업군과 대표 직업 중 가장 관심 있는 직업은 무엇인가요?') + wlines(30) +
  q('?', '그 직업을 이루려면 어떤 공부나 노력이 필요할까요?') + wlines(38) +
  src('<b>자료</b> : 커리어넷 진로심리검사 안내(www.career.go.kr) 재구성'), pid='i_start')

P(1, '<div class="kicker">4. 나, 시작하다</div>' +
  test_head('② 직업흥미검사', '직업흥미는 어떤 직업을 고르고, 적응하고, 오래 일하며 만족하고 성공하는 것과 깊은 관련이 있어요. 일상생활에서 나타나는 나의 직업적 관심과 특정 직업을 얼마나 좋아하는지 알아볼 수 있습니다.',
            'https://m.site.naver.com/1Bf4J', '직업흥미검사<br>바로가기') +
  '<div class="sub">일반 흥미 유형 결과 <small>일상생활의 활동 가운데 좋아하는 흥미</small></div>'
  '<table class="t"><tr><th style="width:50%">1순위 &nbsp;[ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ]형</th><th>2순위 &nbsp;[ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ]형</th></tr>'
  '<tr><td style="height:13mm"><span class="pill">관련 직업군</span></td><td><span class="pill">관련 직업군</span></td></tr>'
  '<tr><td style="height:13mm"><span class="pill">직업 특성</span></td><td><span class="pill">직업 특성</span></td></tr></table>'
  '<div class="sub">선호 직업 상세 결과 <small>직업 상황의 활동 가운데 좋아하는 흥미</small></div>'
  '<table class="t"><tr><th style="width:50%">1순위 &nbsp;[ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ]형</th><th>2순위 &nbsp;[ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ]형</th></tr>'
  '<tr><td style="height:13mm"><span class="pill">관련 직업군</span></td><td><span class="pill">관련 직업군</span></td></tr></table>'
  '<div class="box mt2" style="display:flex;align-items:center;gap:3mm;padding:3mm 5mm"><b>「일반 흥미 – 선호 직업군」 일치 정도</b>'
  '<span style="margin-left:auto;display:flex;gap:5mm">' + ''.join('<span><span style="display:inline-block;width:3.6mm;height:3.6mm;border:1.6px solid var(--pc);border-radius:50%%;vertical-align:-.5mm"></span> %s</span>' % x for x in ['높음', '보통', '낮음']) + '</span></div>' +
  q('?', '관련 직업군과 대표 직업 중 가장 관심 있는 직업은 무엇인가요?') + wlines(26) +
  q('?', '그 직업을 이루려면 어떤 공부나 노력이 필요할까요?') + wlines(30) +
  src('<b>자료</b> : 커리어넷 진로심리검사 안내(www.career.go.kr) 재구성'))

P(1, '<div class="kicker">4. 나, 시작하다</div>' +
  test_head('③ 직업가치관검사', '직업을 고를 때 내가 어떤 가치를 중요하게 여기는지 알아보는 검사예요. 직업가치관은 직업 선택의 중요한 기준이 되며, 자신의 가치와 맞는 직업을 가졌을 때 더 큰 만족감과 성취감을 느끼게 됩니다.',
            'https://m.site.naver.com/1Bf4M', '직업가치관검사<br>바로가기') +
  '<div class="grid g2 mt2">'
  '<div class="card top"><h4>검사 결과 상위 직업가치관 3가지</h4>' + ''.join('<div class="write" style="display:flex;align-items:flex-end;gap:2mm"><span class="pill">%d</span></div>' % i for i in (1, 2, 3)) + '</div>'
  '<div class="card top"><h4>내가 중요하게 생각하는 직업가치관 3가지</h4>' + ''.join('<div class="write" style="display:flex;align-items:flex-end;gap:2mm"><span class="pill">%d</span></div>' % i for i in (1, 2, 3)) + '</div></div>'
  '<div class="sub">4가지 가치 지향 유형 <small>나에게 해당하는 유형에 ○ 표시해 보세요</small></div>'
  '<div class="grid g4">' + ''.join('<div class="card center" style="padding:3mm"><div style="width:15mm;height:15mm;margin:0 auto 1.5mm;border-radius:50%%;border:2.4px dashed %s"></div><b style="color:%s;font-size:11.5pt">%s</b><div class="tiny muted">%s</div></div>' % (c, c, a, b)
     for a, b, c in [('안정 지향', '안정적이고 꾸준한 삶', '#1FA796'), ('의미 지향', '보람과 사회적 의미', '#EE6F73'), ('변화 지향', '새로움과 도전', '#3194E0'), ('성취 지향', '목표 달성과 인정', '#EE9A2E')]) + '</div>'
  '<div class="sub">내가 속한 가치 지향 유형과 관련된 직업</div>'
  '<div class="grid g3">' + ''.join('<div class="card" style="height:13mm;padding:2mm 3mm"><span class="pill">%d</span></div>' % i for i in (1, 2, 3)) + '</div>' +
  q('?', '관련 직업 중 가장 관심 있는 직업은 무엇인가요?') + wlines(22) +
  q('?', '그 직업을 이루려면 어떤 공부나 노력이 필요할까요?') + wlines(26) +
  src('<b>자료</b> : 커리어넷 진로심리검사 안내(www.career.go.kr) 재구성'))

P(1, '<div class="kicker">4. 나, 시작하다</div><h1 class="sec" style="font-size:19pt">내 꿈에 다가가기 위한 준비</h1>' +
  '<div class="grid" style="grid-template-columns:1.1fr 1fr;gap:5mm;margin-top:3mm">'
  '<div class="card top"><h4>오늘부터 만들어 갈 나의 습관 5가지</h4><p class="tiny muted">나에게 맞는 진로를 고르고 꿈을 이루기 위해</p>' +
  ''.join('<div style="display:flex;align-items:center;gap:2.5mm;height:10.5mm;border-bottom:1.3px dotted #C9C3D7"><span style="width:4.4mm;height:4.4mm;border:1.8px solid var(--pc);border-radius:1.2mm;flex:none"></span></div>' for _ in range(5)) +
  '</div><div class="card top" style="border-top-color:#7A68D9"><h4>오늘부터 찾아볼 직업 · 직업군 3가지</h4><p class="tiny muted">세 가지 진로심리검사 결과와 나의 관심사 · 적성을 바탕으로</p>' +
  ''.join('<div style="display:flex;align-items:center;gap:2.5mm;height:10.5mm;border-bottom:1.3px dotted #C9C3D7"><span class="num-badge" style="background:#7A68D9;width:6mm;height:6mm;font-size:9pt">%d</span></div>' % i for i in (1, 2, 3)) +
  '</div></div>'
  '<div class="sub mt3">관심 직업과 관련해 진학할 수 있는 고등학교를 찾아볼까요?</div>'
  '<div class="box tint" style="display:flex;align-items:center;gap:6mm"><div class="qrrow" style="flex:none;gap:8mm">' +
  qr('https://m.site.naver.com/1Bf3I', '커리어넷<br>고등학교 학과정보', 22) + qr('https://m.site.naver.com/1Bf3N', '전북특별자치도교육청<br>진로진학상담실', 22) + '</div>'
  '<div style="flex:1">' + talk('관심 직업과 이어지는<br>학과가 있는 학교를<br>두세 곳 찾아 적어 봐!', 'guide_girl', 22, 'l') + '</div></div>'
  '<table class="t mt2"><tr><th style="width:30%">관심 직업 · 직업군</th><th style="width:34%">관련 고등학교 · 학과</th><th>그 학교에서 배우는 것</th></tr>' +
  ''.join('<tr><td style="height:16.5mm"></td><td></td><td></td></tr>' for _ in range(3)) + '</table>' +
  '<div class="box dash mt2 small"><b>선생님 · 부모님과 이야기 나누기</b> &nbsp;내가 찾은 학교에 대해 어른들은 어떻게 생각하시나요?<div class="write"></div><div class="write"></div></div>')

# ---------- 고등학교 선택 Tip ----------
def ring(title, items, color, light):
    its = ''.join('<span style="display:inline-block;background:#fff;border:1.6px solid %s;border-radius:10mm;padding:.6mm 2.6mm;margin:.8mm;font-size:8.8pt;font-weight:600">%s</span>' % (color, x) for x in items)
    return ('<div style="background:%s;border-radius:6mm;padding:3.5mm;text-align:center"><div style="font-family:Jua;font-size:13.5pt;color:%s;margin-bottom:1mm">%s</div>%s</div>' % (light, color, title, its))
flow11 = r"""
<svg viewBox="0 0 176 82" width="100%" style="display:block;font-family:Pretendard">
 <defs><marker id="ah" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#3194E0"/></marker>
 <marker id="ahx" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#8A859B"/></marker></defs>
 <rect x="1" y="1" width="106" height="9" rx="4.5" fill="#E2F0FC"/><text x="54" y="7.3" font-size="5" font-weight="800" text-anchor="middle" fill="#1E6AA8">전기고 (먼저 선발)</text>
 <rect x="112" y="1" width="63" height="9" rx="4.5" fill="#FFEDEB"/><text x="143.5" y="7.3" font-size="5" font-weight="800" text-anchor="middle" fill="#B9474C">후기고 (나중에 선발)</text>
 <g font-size="4.2" font-weight="700" text-anchor="middle">
  <circle cx="16" cy="28" r="13" fill="#5E7E8C"/><text x="16" y="27" fill="#fff">산업수요</text><text x="16" y="32" fill="#fff">맞춤형고</text>
  <circle cx="53" cy="28" r="13" fill="#7FA0A8"/><text x="53" y="27" fill="#fff">전문계열</text><text x="53" y="32" fill="#fff">특별전형</text>
  <circle cx="90" cy="28" r="13" fill="#9DB9BD"/><text x="90" y="27" fill="#fff">전문계열</text><text x="90" y="32" fill="#fff">일반전형</text>
  <circle cx="127" cy="28" r="13" fill="#F09A93"/><text x="127" y="27" fill="#fff">외고·국제고</text><text x="127" y="32" fill="#fff">·자사고</text>
  <circle cx="162" cy="28" r="12" fill="#EE6F73"/><text x="162" y="27" fill="#fff">평준화</text><text x="162" y="32" fill="#fff">일반고</text>
  <circle cx="70" cy="62" r="11" fill="#B79BA0"/><text x="70" y="61" fill="#fff">대안·예체</text><text x="70" y="66" fill="#fff">일반전형</text>
  <circle cx="150" cy="62" r="11" fill="#C9A3A6"/><text x="150" y="61" fill="#fff">비평준화</text><text x="150" y="66" fill="#fff">일반고</text>
 </g>
 <g fill="none" stroke="#3194E0" stroke-width="1.2" marker-end="url(#ah)">
  <path d="M26 19 Q35 12 43 19"/><path d="M63 19 Q72 12 80 19"/><path d="M100 19 Q108 12 116 19"/><path d="M137 19 Q144 13 151 19"/>
 </g>
 <g font-size="3.4" font-weight="700" fill="#1E6AA8" text-anchor="middle"><text x="35" y="13">불합격 시 지원</text><text x="72" y="13">불합격 시 지원</text><text x="108" y="13">불합격 시 지원</text><text x="144.5" y="13.5">동시 지원 가능</text></g>
 <g fill="none" stroke="#8A859B" stroke-width="1" stroke-dasharray="2 1.5" marker-end="url(#ahx)"><path d="M20 41 Q30 60 58 62"/><path d="M53 41 Q56 52 62 54"/><path d="M127 41 Q130 58 138 61"/></g>
 <g font-size="7" font-weight="800" fill="#E0403F"><text x="32" y="55">×</text><text x="53.5" y="50">×</text><text x="128" y="53">×</text></g>
 <text x="2" y="81" font-size="3.4" fill="#8A859B">× : 동시에 지원할 수 없음(앞 단계 합격자는 뒤 단계에 지원 불가)</text>
</svg>"""
P(1, '<div class="tipflag" style="font-size:15pt">고등학교 선택 Tip</div>'
  '<div class="grid" style="grid-template-columns:1fr 1fr;gap:4mm">'
  '<div class="card"><span class="pill solid">Tip 1</span> <b>고등학교를 고를 때 생각할 것들</b><div class="grid mt1" style="gap:2.5mm">' +
  ring('나의 특성', ['흥미', '적성', '성격', '가치관', '신체적 조건'], '#EE6F73', '#FFEDEB') +
  ring('상급 학교 정보', ['학교 분위기', '교육과정', '교내 프로그램', '학비', '통학 거리', '대학 진학·취업 가능성'], '#1FA796', '#DDF4F0') +
  ring('주변의 조언', ['부모님', '선생님', '진로 전문가'], '#EE9A2E', '#FFF1DC') +
  '</div></div>'
  '<div class="card"><span class="pill solid">Tip 2</span> <b>중학교 내신 성적은 이렇게!</b>'
  '<table class="t mt1 small"><tr><td class="h" style="width:22%">무엇을</td><td>교과 성취도 환산점수 + 출결 + 봉사활동 + 행동특성 및 종합의견·창의적 체험활동<br><span class="muted tiny">(학교별 학업성적관리규정 참조)</span></td></tr>'
  '<tr><td class="h">언제까지</td><td><b>마이스터고</b> : 3학년 1학기 기말 성적까지<br><b>전기고</b> : 3학년 2학기 1차 지필(중간)까지<br><b>후기고</b> : 3학년 2학기 기말 성적까지</td></tr></table>'
  '<div class="box tint mt1 small" style="padding:2.5mm 3.5mm">일반고 내신 300점 = <b>교과 240</b> + 출결 30 + 봉사 15 + 행동특성·창체 15 <span class="muted">(자세히는 {{ii_gen}}쪽)</span></div>' +
  '<div class="mt1">' + talk('3학년 2학기 성적까지<br>들어가는 경우가 많아.<br>끝까지 힘내기!', 'pencil_girl', 17, 'l', True) + '</div></div></div>'
  '<div class="card mt2"><span class="pill solid">Tip 3</span> <b>고등학교 입시는 ‘전기’와 ‘후기’로 나뉘어요</b>' + flow11 +
  '<p class="small mt1">전기고에 <b>합격하면</b> 후기고에 지원할 수 없어요. 지원 순서와 중복 지원 가능 여부는 해마다 바뀔 수 있으니 <span class="hl">전북특별자치도 고등학교 입학전형 기본계획</span>을 꼭 확인하세요.</p></div>' +
  src('<b>자료</b> : 전북특별자치도교육청, 「궁금한 이야기 02 고등학교 입시제도」 및 고등학교 입학전형 기본계획 재구성'), pid='i_tip')
