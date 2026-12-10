# -*- coding: utf-8 -*-
# 마무리 : 마스터 활동 · 정답 · 참고 자료 · 만든 사람들 · 뒤표지
traits = [('#EE6F73', '#FFEDEB', '🔧', ['물건이나 기계를 잘 다뤄요', '실용적이에요', '몸을 쓰는 일이 좋아요', '단순하고 분명한 게 좋아요']),
          ('#3194E0', '#E2F0FC', '🔍', ['호기심이 많아요', '현상을 분석해요', '관찰을 잘해요', '혼자서도 잘해요(독립적)']),
          ('#7A68D9', '#EEEBFF', '🎨', ['무언가 만드는 게 좋아요', '감성적이에요', '표현력이 풍부해요', '상상을 즐겨요']),
          ('#1FA796', '#DDF4F0', '🤝', ['남을 돕는 일이 좋아요', '이해심이 많아요', '처음 본 사람과 금방 친해져요', '긍정적이에요']),
          ('#EE9A2E', '#FFF1DC', '🚩', ['리더 역할이 좋아요', '외향적이에요', '모험을 즐겨요', '활동적이에요']),
          ('#5B4B8A', '#EFEAF8', '🗂️', ['정리정돈을 잘해요', '신중해요', '안정적인 게 좋아요', '소속감을 중요하게 여겨요'])]
tcol = ''.join(
  '<div style="background:%s;border-radius:3.5mm;padding:2mm 2.2mm;display:flex;flex-direction:column">'
  '<div style="text-align:center;font-size:13pt">%s</div>%s'
  '<div style="margin-top:auto;padding-top:1.5mm;border-top:1.4px dashed %s;display:flex;justify-content:space-between" class="tiny"><b>(&nbsp;&nbsp;&nbsp;)개</b><b>순위 (&nbsp;&nbsp;&nbsp;)</b></div></div>'
  % (bg, e, ''.join('<div class="tiny" style="display:flex;gap:1mm;align-items:flex-start;margin:.8mm 0;line-height:1.3"><span style="flex:none;width:2.8mm;height:2.8mm;border:1.3px solid %s;border-radius:.6mm;margin-top:.3mm;background:#fff"></span>%s</div>' % (c, w) for w in ws_), c)
  for c, bg, e, ws_ in traits)

def step(n, title, color, inner):
    return ('<div style="border:2px solid %s;border-radius:5mm;padding:3mm 4mm 3.5mm;margin-top:3mm;position:relative;background:#fff">'
            '<div style="position:absolute;top:-3.6mm;left:5mm;background:%s;color:#fff;font-family:Jua;font-size:11.5pt;padding:.4mm 4mm;border-radius:10mm">STEP %d · %s</div>%s</div>') % (color, color, n, title, inner)
def cloud(lbl, h, c):
    return ('<div style="background:%s;border-radius:5mm 5mm 5mm 1mm;padding:2mm 3mm;min-height:%smm"><b class="small">%s</b></div>') % (c, h, lbl)

P(0, '<div style="display:flex;justify-content:space-between;align-items:flex-end">'
  '<div><div class="kicker" style="--pc:#5B4B8A;--pl:#EFEAF8">MASTER ACTIVITY</div>'
  '<h1 style="font-family:Jua;font-weight:400;font-size:21pt;line-height:1.25;color:#2A2340">나를 알고, 미래를 그리고,<br>고교를 선택하다 <span style="color:#EE6F73">마스터 활동</span></h1></div>'
  '<div class="small" style="border:1.6px solid var(--line);border-radius:3mm;padding:2mm 4mm;background:#fff">원광여자중학교 3학년 &nbsp;&nbsp;&nbsp;반 &nbsp;&nbsp;&nbsp;번<br>이름 :</div></div>'
  '<p class="small mt1">지금까지 이 책에서 활동한 내용을 한 페이지로 모아 볼까요? 앞에서 쓴 내용을 다시 넘겨 보며 정리해 보세요.</p>' +
  step(1, '나의 특성', '#EE6F73',
       '<div class="small mb1">나에게 해당하는 말에 모두 ✔ 하고, 칸마다 개수를 세어 순위를 매겨 보세요.</div>'
       '<div class="grid" style="grid-template-columns:repeat(6,1fr);gap:2mm">' + tcol + '</div>'
       '<div class="grid g2 mt1" style="gap:3mm">' + cloud('개수가 많은 칸으로 본 ‘나’는?', 19, '#FFEDEB') + cloud('진로심리검사({{i_start}}쪽) 결과와 비교하면?', 19, '#FFEDEB') + '</div>') +
  step(2, '나의 학업', '#3194E0',
       '<div class="grid g3" style="gap:2.5mm">' + cloud('가장 재미있었던 과목', 21, '#E2F0FC') + cloud('가장 적극적으로 참여한 과목', 21, '#E2F0FC') + cloud('성적이 좋은 과목', 21, '#E2F0FC') + '</div>'
       '<div class="grid g2 mt1" style="gap:2.5mm">' + cloud('나만의 학습법', 21, '#E2F0FC') + cloud('고등학교에서 더 탐구하고 싶은 과목', 21, '#E2F0FC') + '</div>') +
  step(3, '나의 미래', '#1FA796',
       '<div class="grid g3" style="gap:2.5mm">' + cloud('관심 분야', 27, '#DDF4F0') + cloud('하고 싶은 일 · 직업', 27, '#DDF4F0') + cloud('이루고 싶은 목표', 27, '#DDF4F0') + '</div>'
       '<div style="margin-top:2.5mm;display:flex;align-items:center;gap:3mm;background:#2A2340;color:#fff;border-radius:4mm;padding:2.6mm 4mm">'
       '<span style="font-family:Jua;font-size:12pt;flex:none">그래서 나는</span><span style="flex:1;border-bottom:1.4px dashed #9A8CE6;height:6mm"></span>'
       '<span style="font-family:Jua;font-size:12pt;flex:none">고등학교를 선택할래요!</span></div>'), kind='normal', pid='master')

# ---------- 정답 ----------
def ans(n, q, a):
    return ('<div style="display:flex;gap:3mm;padding:1.8mm 0;border-bottom:1px dashed var(--line)"><span class="num-badge" style="flex:none">%s</span>'
            '<div class="small" style="flex:1">%s</div><div class="small" style="flex:none;width:62mm;color:#C9474C;font-weight:700">%s</div></div>') % (n, q, a)
P(0, '<h1 class="sec"><span class="n" style="background:#5B4B8A">✔</span>탐구활동 정답</h1>'
  '<p class="lead">스스로 먼저 풀어 본 다음, 정답을 확인해요. 틀린 문제는 해당 쪽으로 돌아가 다시 읽어 보세요.</p>'
  '<div class="card top mt2" style="--pc:#7A68D9"><h4>2022 개정 교육과정 톺아보기 <span class="tiny muted">({{iii_cur}}쪽부터 참고)</span></h4>' +
  ans(1, '2022 개정 교육과정의 주요 방향', '개별성·다양성 / 분권화·자율화 /<br>공공성·책무성 / 디지털 기반 교육') +
  ans(2, '고교 과목 구조', '1학년 : 공통과목<br>2·3학년 : 선택과목(일반·진로·융합 선택)') +
  ans('3-1', '9등급제 → ( )로 개편', '5등급제') +
  ans('3-2', '1~4등급 비율', '10% · 24% · 32% · 24%') +
  ans('3-3', '사회·( ) 교과의 융합선택 ( )과목', '과학 / 9') +
  ans('3-4', '모든 과목의 ( )가 대학에 제공', '성취도') + '</div>'
  '<div class="card top mt3" style="--pc:#7A68D9"><h4>일반고 톺아보기 ② — 일반고의 특징 <span class="tiny muted">({{iii_gen}}쪽부터 참고)</span></h4>' +
  ans('①', '고등학교 교과 수업 시간', '50분') +
  ans('②', '보충 과정을 이수해야 하는 학업성취율 기준', '40%') +
  ans('③', '1학년 / 2·3학년 때 배우는 교과', '공통과목 / 선택과목') +
  ans('④', '시간표가 같은 학년 / 다를 수 있는 학년', '1학년 / 2·3학년') +
  ans('⑤', '1년 교과 이수 학점 / 3년 6학기 교과 이수 학점', '29학점 / 174학점') + '</div>' +
  '<div class="mt3">' + talk('다 맞혔다면 고등학교 공부의 <b>기본 지도</b>를 손에 넣은 거야. 틀려도 괜찮아, 지금 알게 된 게 중요하지!', w=26, fill=True) + '</div>',
  pid='answers')

# ---------- 참고 자료 ----------
refs = [
 ('교육과정 · 평가', [
   ('교육부(2022). 「초·중등학교 교육과정 총론」. 교육부 고시 제2022-33호.', 'https://ncic.re.kr'),
   ('교육부(2023. 12. 27.). 「2028 대학입시제도 개편 확정안」 보도자료.', 'https://www.moe.go.kr'),
   ('교육부·한국교육과정평가원(2025). 2028학년도 대학수학능력시험 시험 영역 및 시간 발표.', 'https://www.suneung.re.kr'),
   ('한국교육과정평가원(2023). 「성취평가제 이해와 실제」.', 'https://stas.moe.go.kr'),
   ('이주연 외(2023). 「2022 개정 교육과정에 따른 초·중학교 교육과정 편성·운영 방안」. 한국교육과정평가원.', 'https://www.kice.re.kr'),
   ('교육부(2024). 「학교생활기록부 기재요령(고등학교)」.', 'https://www.moe.go.kr')]),
 ('고입 · 고교 정보', [
   ('전북특별자치도교육청(2025). 「2026학년도 고등학교 입학전형 기본계획」.', 'https://www.jbe.go.kr'),
   ('전북특별자치도교육청(2025). 「직업계고 진로 가이드북」.', 'https://www.jbe.go.kr'),
   ('전북특별자치도교육청(2025). 「진로연계교육 자료집 — 나를 알고, 고교를 선택하고, 미래를 그리다」.', 'https://www.jbe.go.kr'),
   ('고교학점제 지원센터.', 'https://www.hscredit.kr'),
   ('학교알리미 — 학교별 교육과정·공시 정보.', 'https://www.schoolinfo.go.kr')]),
 ('진로 · 진학 · 취업 플랫폼', [
   ('커리어넷(한국직업능력연구원) — 진로심리검사, 직업·학과 정보.', 'https://www.career.go.kr'),
   ('고용24(고용노동부) — 직업심리검사, 채용 정보.', 'https://www.work24.go.kr'),
   ('진로체험망 꿈길(교육부).', 'https://www.ggoomgil.go.kr'),
   ('대학어디가(한국대학교육협의회) — 대입정보포털.', 'https://www.adiga.kr'),
   ('하이파이브(교육부·한국직업능력연구원) — 직업계고 정보.', 'https://www.hifive.go.kr')]),
]
fn = 0
rb = ''
for head, items in refs:
    rb += '<div class="sub" style="margin-top:4mm">%s</div>' % head
    for t, u in items:
        fn += 1
        rb += ('<div class="small" style="display:flex;gap:2.5mm;padding:1.1mm 0;border-bottom:1px dotted var(--line)"><sup style="flex:none;color:var(--pc);font-weight:700;width:5mm">%d)</sup>'
               '<span style="flex:1">%s <a href="%s" style="color:#3D6FE0">%s</a></span></div>') % (fn, t, u, u.replace('https://', ''))
P(0, '<h1 class="sec"><span class="n" style="background:#5B4B8A">📚</span>참고 자료</h1>'
  '<p class="lead">이 책을 만들 때 참고한 자료예요. 제도와 수치는 해마다 바뀔 수 있으니 <b>진학 직전에 반드시 최신 자료</b>를 확인하세요.</p>' + rb +
  '<div class="box tint mt3 tiny" style="padding:3mm 4mm">※ 고입 일정, 모집 인원, 학교·학과 정보는 2025년 자료 기준이에요. 실제 지원 전에는 <b>해당 연도 전북특별자치도교육청 고등학교 입학전형 기본계획</b>과 각 학교 입학 요강을 확인하세요.<br>'
  '※ 이 책의 QR코드 중 일부는 원 자료집의 단축 주소를 그대로 사용했어요. 연결이 되지 않으면 담임 선생님이나 진로 선생님께 알려 주세요.</div>', pid='refs')

# ---------- 메모 ----------
P(0, '<h1 class="sec"><span class="n" style="background:#5B4B8A">✎</span>나의 진로 메모</h1>'
  '<p class="lead">상담 내용, 학교 설명회에서 들은 이야기, 궁금한 점을 자유롭게 적어 두세요.</p>' +
  '<div class="grid g2" style="gap:3mm">' + ''.join('<div class="card" style="padding:2.5mm 3.5mm"><span class="pill" style="--pl:#EFEAF8;--pd:#5B4B8A">%s</span>' % t + wlines(64) + '</div>' for t in ['고등학교 설명회 메모', '진로 상담 메모', '궁금한 점 · 더 알아볼 것', '부모님과 나눈 이야기']) + '</div>' +
  '<div class="mt2">' + wbox(42, '<b class="small">나에게 보내는 한마디</b>', 'background:#FFF8E6;border-color:#F3D48A') + '</div>', pid='memo')

# ---------- 만든 사람들 ----------
P(0, '<div style="height:100%;display:flex;flex-direction:column;justify-content:center;padding:0 8mm">'
  '<div class="kicker" style="--pc:#5B4B8A;--pl:#EFEAF8;align-self:flex-start">CREDITS</div>'
  '<h1 style="font-family:Jua;font-weight:400;font-size:22pt;color:#2A2340;margin-bottom:5mm">이 책을 만든 사람들</h1>'
  '<div class="card" style="padding:5mm 6mm"><h4>원 자료 연구 · 개발</h4>'
  '<table class="small" style="width:100%;border-collapse:collapse;line-height:2"><tr><td style="width:28mm;color:var(--mute)">연구 총괄</td><td>전북특별자치도교육청 최성민 장학사</td></tr>'
  '<tr><td style="color:var(--mute)">연구 교사</td><td>김병관, 김소형, 김윤섭, 김솔지, 박연주, 박혜영</td></tr>'
  '<tr><td style="color:var(--mute)">최종 편집</td><td>김병관</td></tr></table>'
  '<p class="tiny muted mt1">진로 연계 자료를 연구할 수 있는 분위기를 만들어 주신 전북특별자치도교육청 최성민 장학사님, 그리고 진로 연계 관련 자료와 정보를 모으고 현장의 경험을 녹여 깊이 있는 활동 자료를 만들어 주신 선생님들께 감사드립니다.</p></div>'
  '<div class="card mt2" style="padding:5mm 6mm"><h4>원광여자중학교 판 재구성</h4>'
  '<table class="small" style="width:100%;border-collapse:collapse;line-height:2"><tr><td style="width:28mm;color:var(--mute)">재구성 · 검토</td><td>원광여자중학교 진로연계교육 담당 (&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)</td></tr>'
  '<tr><td style="color:var(--mute)">디자인 초안</td><td>Claude(Anthropic) — 편집·디자인 초안 작성 보조</td></tr>'
  '<tr><td style="color:var(--mute)">발행</td><td>2026년 &nbsp;&nbsp;&nbsp;월</td></tr></table></div>'
  '<div class="mt3">' + talk('중학교 3학년의 마지막 겨울, 이 책이 <b>나를 믿고 한 걸음 내딛는</b> 작은 나침반이 되었으면 좋겠어!', w=26, fill=True) + '</div></div>',
  pid='credits')

# ---------- 뒤표지 ----------
P(0, '<svg viewBox="0 0 210 297" width="210mm" height="297mm" style="position:absolute;inset:0">'
  '<defs><linearGradient id="bk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5B4B8A"/><stop offset="1" stop-color="#2A2340"/></linearGradient></defs>'
  '<rect width="210" height="297" fill="url(#bk)"/>'
  '<path d="M-10 250 C 50 215, 90 262, 130 228 S 200 190, 230 205" fill="none" stroke="#FFFFFF" stroke-opacity=".12" stroke-width="16" stroke-linecap="round"/>'
  '<path d="M-10 250 C 50 215, 90 262, 130 228 S 200 190, 230 205" fill="none" stroke="#FFE08A" stroke-width=".8" stroke-dasharray="3 3"/>'
  + ''.join('<circle cx="%d" cy="%d" r="%s" fill="#fff" opacity="%s"/>' % (x, y, r, o) for x, y, r, o in
            [(30, 40, .8, .7), (170, 30, 1.1, .8), (150, 80, .6, .6), (45, 120, .7, .5), (185, 140, .9, .7), (20, 190, .6, .6), (100, 25, .5, .6), (120, 160, .7, .4)]) +
  '<circle cx="42" cy="236" r="5" fill="#EE6F73"/><circle cx="105" cy="245" r="5" fill="#7A68D9" stroke="#fff" stroke-width=".8"/><circle cx="168" cy="212" r="5" fill="#1FA796"/></svg>'
  '<div style="position:absolute;left:22mm;right:22mm;top:70mm;color:#fff">'
  '<div style="font-family:GowunBatang;font-weight:700;font-size:15pt;line-height:2;opacity:.95">지금의 나를 찬찬히 들여다보는 일,<br>내일의 나를 그려 보는 일,<br>그리고 그 길로 가는 학교를 고르는 일.</div>'
  '<div style="font-family:Jua;font-size:19pt;margin-top:8mm;color:#FFE08A">정답은 없지만, 나만의 답은 있어요.</div></div>'
  '<div style="position:absolute;left:22mm;right:22mm;bottom:24mm;display:flex;justify-content:space-between;align-items:flex-end;color:#fff">'
  '<div><div style="font-family:Jua;font-size:13pt;opacity:.85">나를 알고 · 미래를 그리고 · 고교를 선택하다</div>'
  '<div style="font-family:GowunBatang;font-weight:700;font-size:20pt;margin-top:2mm">원광여자중학교</div></div>'
  '<div class="tiny" style="text-align:right;opacity:.75;line-height:1.6">원 자료 : 전북특별자치도교육청<br>진로연계교육 자료집(2025)</div></div>', kind='back', pid='back')
