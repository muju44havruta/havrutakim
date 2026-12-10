# -*- coding: utf-8 -*-
# Ⅱ. 고등학교 미리보기
import math
divider(2, 'Ⅱ', '고등학교 미리보기',
 '중학교를 졸업하면 어떤 고등학교에 갈 수 있을까요? 전북특별자치도에는 <b>100곳이 넘는 고등학교</b>가 있고, '
 '학교마다 목적과 배우는 내용, 뽑는 방법이 달라요.<br>고등학교의 유형과 우리 지역의 학교를 살펴보고, '
 '<span class="hl">관심 있는 학교의 누리집</span>을 직접 찾아가 봅시다.',
 [('전북특별자치도 고등학교 유형', 'ii_type'), ('전북특별자치도 고등학교 현황', 'ii_map'), ('고등학교 생활 Tip', 'ii_life'),
  ('일반고 미리보기', 'ii_gen'), ('특수목적고 미리보기', 'ii_sp'), ('직업계고 미리보기', 'ii_voc'), ('고등학교 생활 Tip · 고교학점제', 'ii_credit')], 'p2')

# ---------- 1. 고등학교 유형 ----------
types = [
 ('일반고', '#1FA796', '인문·사회 과정, 자연 과정 등 <b>일반계 교육과정</b>을 이수하는 고등학교', '평준화 일반고 · 비평준화 일반고 · 자율형 공립고'),
 ('자율고', '#3194E0', '학교 운영의 자율성이 보장되어 <b>자율적이고 개성 있는 교육</b>을 목표로 하는 고등학교', '자율형 공립고(*) · 자율형 사립고(전주 상산고)'),
 ('특수목적고', '#7A68D9', '특수 분야의 <b>전문적인 교육</b>을 목표로 하는 고등학교', '전북과학고 · 전북외국어고 · 전북체육고 · 예술고'),
 ('직업계고', '#EE9A2E', '<b>전문 직업인 양성</b>을 목표로 하는 고등학교', '특성화고 · 마이스터고(산업수요 맞춤형고)'),
]
tc = ''.join(('<div class="card" style="border-top:2.6mm solid %s;padding:3.5mm 4mm"><div style="font-family:Jua;font-size:17pt;color:%s">%s</div>'
              '<div style="font-size:9.6pt;min-height:15mm">%s</div><div class="tiny" style="background:#F6F4FB;border-radius:2mm;padding:1.4mm 2.4mm;margin-top:1.5mm"><b>예</b> %s</div></div>') % (c, c, n, d, e)
             for n, c, d, e in types)
cmp_rows = [
 ('입학 방식', '해당 지역 학생 모두가 같은 절차를 거쳐요. 희망 학교를 적어 내지만, 최종 학교는 <b>추첨·배정</b>으로 정해져요.', '성적, 면접 등 학교마다 정한 방법으로 <b>학교가 학생을 선발</b>해요.'),
 ('학생 구성', '다양한 학업 성취도를 가진 학생들이 고르게 섞여 있어요.', '비슷한 학업 성취도의 학생들이 모일 수 있어요.'),
 ('교육 환경', '학교 간 차이가 비교적 적고 균등한 편이에요.', '학교마다 교육 환경과 프로그램의 차이가 큰 편이에요.'),
 ('학교 선택', '학생·학부모의 학교 선택권이 제한돼요.', '희망하는 학교를 골라 지원할 수 있어요.'),
]
P(2, sec('1', '전북특별자치도 고등학교 유형', '고등학교는 목적에 따라 크게 네 가지로 나눌 수 있어요.') +
  '<div class="grid g2">' + tc + '</div>' +
  '<div class="sub mt3">일반고는 다시 <span style="color:#EE6F73">평준화</span>와 <span style="color:#3194E0">비평준화</span>로 나뉘어요</div>'
  '<table class="t small"><tr><th style="width:16%">구분</th><th style="background:#EE6F73">평준화 지역 <span style="font-weight:500">(전주 · 군산 · 익산)</span></th><th style="background:#3194E0">비평준화 지역 <span style="font-weight:500">(그 밖의 시·군)</span></th></tr>' +
  ''.join('<tr><td class="h">%s</td><td>%s</td><td>%s</td></tr>' % r for r in cmp_rows) + '</table>' +
  '<div class="mt2">' + talk('우리 학교가 있는 <b>익산</b>은 시내(동 지역)가 평준화 지역이야.<br>읍·면 지역 학교는 비평준화로 따로 뽑으니 꼭 구분해 둬!', 'guide_girl', 24, 'l', True) + '</div>' +
  src('<b>자료</b> : 전북특별자치도교육청 진로연계교육 자료(2025) 재구성 · 평준화 지역과 배정 방식은 해당 학년도 고등학교 입학전형 기본계획에서 확인'), pid='ii_type')

# ---------- 2. 현황 지도 ----------
HEX = {  # (row, col)
 '군산': (0, 0), '익산': (0, 1), '완주': (0, 2), '무주': (0, 3),
 '김제': (1, 0), '전주': (1, 1), '진안': (1, 2), '장수': (1, 3),
 '부안': (2, 0), '정읍': (2, 1), '임실': (2, 2), '남원': (2, 3),
 '고창': (3, 0), '순창': (3, 1)}
def hexmap(counts, color, light, note, marks=None, unit='곳'):
    R = 17.0; w = math.sqrt(3) * R
    mx = max(counts.values()) or 1
    g = ''
    for name, (r, c) in HEX.items():
        cx = 22 + c * w + (r % 2) * w / 2; cy = 22 + r * 1.5 * R
        pts = ' '.join('%.2f,%.2f' % (cx + R * 0.96 * math.cos(math.radians(30 + 60 * k)), cy + R * 0.96 * math.sin(math.radians(30 + 60 * k))) for k in range(6))
        n = counts.get(name, 0)
        t = 0.18 + 0.82 * (n / mx) if n else 0.06
        stroke = ' stroke="#2A2340" stroke-width="1.6"' if name == '익산' else ' stroke="#fff" stroke-width="1"'
        g += '<polygon points="%s" fill="%s" fill-opacity="%.2f"%s/>' % (pts, color, t, stroke)
        fc = '#fff' if t > 0.55 else '#2A2340'
        g += '<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Jua" font-size="6" fill="%s">%s</text>' % (cx, cy - 2, fc, name)
        g += '<text x="%.1f" y="%.1f" text-anchor="middle" font-family="Jua" font-size="8.2" fill="%s">%s</text>' % (cx, cy + 7.5, fc, (str(n) if n else '–'))
        if name == '익산':
            g += '<g transform="translate(%.1f %.1f)"><rect x="-11" y="-5" width="22" height="7" rx="3.5" fill="#2A2340"/><text y="-.2" text-anchor="middle" font-size="3.8" font-weight="700" fill="#fff" font-family="Pretendard">우리 학교</text></g>' % (cx, cy - 18)
    if marks:
        for name, lab in marks:
            r, c = HEX[name]; cx = 22 + c * w + (r % 2) * w / 2; cy = 22 + r * 1.5 * R
            g += '<g transform="translate(%.1f %.1f)"><circle r="4.6" fill="#FFE58F" stroke="#2A2340" stroke-width=".8"/><text y="1.6" text-anchor="middle" font-size="4.4" font-weight="800" font-family="Pretendard" fill="#2A2340">%s</text></g>' % (cx + 11, cy + 9, lab)
    return '<svg viewBox="0 0 150 128" width="100%%" style="display:block">%s</svg>' % g

gen = {'전주': 23, '군산': 8, '익산': 13, '김제': 8, '남원': 6, '정읍': 10, '완주': 3, '진안': 3, '무주': 4, '장수': 4, '임실': 1, '순창': 3, '고창': 5, '부안': 5}
P(2, sec('2', '전북특별자치도 고등학교 현황', '가. 일반고 · 자율고 · 특수목적고 — 지역 이름 아래 숫자는 그 지역의 일반고(자율형 공립고 포함) 수예요.') +
  '<div class="grid" style="grid-template-columns:1.45fr 1fr;gap:5mm;align-items:start">'
  '<div class="box" style="padding:3mm">' + hexmap(gen, '#1FA796', '#DDF4F0', '', [('익산', '과'), ('군산', '외'), ('완주', '체'), ('전주', '자')]) + '</div>'
  '<div><div class="box tint small"><h4>지도 읽는 법</h4><ul class="dot">'
  '<li>색이 진할수록 학교가 많은 지역이에요.</li><li><b>노란 동그라미</b>는 특수목적고·자율형 사립고가 있는 곳이에요.</li>'
  '<li>실제 위치를 단순하게 바꾼 <b>그림 지도</b>예요.</li></ul></div>'
  '<table class="t small mt2"><tr><th colspan="2">특수목적고 · 자율형 사립고 (4곳)</th></tr>'
  '<tr><td class="h" style="width:12mm">과</td><td><b>전북과학고</b> · 익산</td></tr><tr><td class="h">외</td><td><b>전북외국어고</b> · 군산</td></tr>'
  '<tr><td class="h">체</td><td><b>전북체육고</b> · 완주</td></tr><tr><td class="h">자</td><td><b>상산고</b>(자율형 사립고) · 전주</td></tr></table></div></div>'
  '<div class="grid g3 mt2">'
  '<div class="card center" style="padding:3mm"><div class="tiny muted">평준화 지역 (전주·군산·익산 시내)</div><div style="font-family:Jua;font-size:22pt;color:#EE6F73">39<span style="font-size:12pt">곳</span></div></div>'
  '<div class="card center" style="padding:3mm"><div class="tiny muted">비평준화 지역 (그 밖의 시·군, 익산 읍·면)</div><div style="font-family:Jua;font-size:22pt;color:#3194E0">57<span style="font-size:12pt">곳</span></div></div>'
  '<div class="card center" style="padding:3mm"><div class="tiny muted">특수목적고 · 자율형 사립고</div><div style="font-family:Jua;font-size:22pt;color:#7A68D9">4<span style="font-size:12pt">곳</span></div></div></div>'
  '<div class="box line mt2" style="border-width:2px"><div style="display:flex;align-items:center;gap:3mm;margin-bottom:1.5mm"><span class="tipflag" style="margin:0;font-size:12pt">우리 동네 익산 들여다보기</span><span class="small muted">원광여중 학생들이 많이 지원하는 익산의 고등학교</span></div>'
  '<div class="grid g4" style="gap:2.5mm">' + ''.join('<div style="background:%s;border-radius:3mm;padding:2.2mm 2.8mm"><div style="font-family:Jua;font-size:11.5pt;color:%s">%s <span style="font-size:15pt">%s</span></div><div class="tiny" style="line-height:1.45">%s</div></div>' % x for x in [
     ('#FFEDEB', '#B9474C', '평준화 일반고', '8', '여고 4 · 공학 1 · 남고 3<br>원광여고, 이리여고, 이일여고, 이리남성여고, 전북제일고(공학)'),
     ('#E2F0FC', '#1E6AA8', '비평준화 일반고', '5', '읍·면 지역<br>함열여고, 여산고·익산고(공학) 등'),
     ('#EEEBFF', '#5443B0', '특수목적고', '1', '전북과학고<br>(수학·과학 영재)'),
     ('#FFF1DC', '#B86E10', '직업계고', '5', '이리공업고, 전북기계공고(마이스터), 원광보건고, 진경여고, 함열여고')]) + '</div></div>'
  '<p class="tiny muted mt1">※ 학교 수는 원자료(2025년 전북 진로연계교육 자료) 기준이며, 학교 신설·통폐합에 따라 달라질 수 있어요. 자세한 학교 목록은 다음 쪽에 있어요.</p>' +
  src('<b>자료</b> : 전북특별자치도교육청 진로연계교육 자료집(2025) 「전북특별자치도 고등학교 현황」 재구성'), pid='ii_map')

# 학교 목록 (여고 / 공학 / 남고)
def schools(region, cnt, girls, coed, boys, star=False):
    def row(lbl, col, items):
        if not items:
            return ''
        return ('<div style="display:flex;gap:2mm;margin:1.2mm 0;align-items:flex-start"><span class="pill" style="flex:none;background:%s;color:#fff;min-width:11mm;text-align:center">%s</span>'
                '<span style="font-size:9.2pt">%s</span></div>') % (col, lbl, ', '.join(items))
    hl = 'border:2px solid #2A2340;' if star else ''
    return ('<div class="card" style="padding:3mm 3.5mm;%s"><div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px dashed var(--line);padding-bottom:1.2mm;margin-bottom:1mm">'
            '<span style="font-family:Jua;font-size:13.5pt">%s%s</span><span class="pill solid">%d곳</span></div>%s%s%s</div>') % (
        hl, region, ' <span class="tiny" style="background:#2A2340;color:#fff;border-radius:2mm;padding:.2mm 1.5mm;font-family:Pretendard">우리 학교</span>' if star else '', cnt,
        row('여고', '#EE6F73', girls), row('공학', '#1FA796', coed), row('남고', '#B5B0C2', boys))

P(2, '<div class="kicker">2. 전북특별자치도 고등학교 현황</div><h1 class="sec" style="font-size:18pt">평준화 지역 일반고 <small class="muted" style="font-family:Pretendard;font-size:9pt">(*는 자율형 공립고)</small></h1>' +
  '<div class="box tint small mb2" style="display:flex;gap:3mm;align-items:center"><b style="flex:none">여학생은</b> <span><span class="pill" style="background:#EE6F73;color:#fff">여고</span> 와 <span class="pill" style="background:#1FA796;color:#fff">공학</span> 에 지원할 수 있어요. 남고는 흐리게 표시했어요.</span></div>'
  '<div class="grid g2" style="gap:3.5mm">' +
  schools('익산시 (시내)', 8, ['원광여고', '이리여고', '이일여고', '이리남성여고'], ['전북제일고'], ['남성고', '원광고', '이리고'], True) +
  schools('군산시', 8, ['군산여고', '군산영광여고', '군산중앙여고'], ['군산상일고'], ['군산고', '*군산동고', '군산제일고', '군산중앙고']) +
  '</div><div class="mt2">' +
  schools('전주시', 23, ['근영여고', '기전여고', '성심여고', '유일여고', '전북여고', '전주사대부고', '*전주솔내고', '*전주여고', '전주중앙여고'],
          ['*양현고', '전북사대부고', '전주제일고', '한일고', '호남제일고'], ['동암고', '신흥고', '영생고', '완산고', '우석고', '전라고', '전일고', '*전주고', '해성고']) +
  '</div>' +
  '<div class="grid mt2" style="grid-template-columns:1fr 1.25fr;gap:4mm;align-items:center">' + talk('관심 가는 학교에<br>동그라미를 쳐 볼까?', 'pencil_girl', 20, 'l', True) +
  '<div class="box dash small"><b>나의 관심 학교 메모</b><div class="write"></div><div class="write"></div></div></div>' +
  src('<b>자료</b> : 전북특별자치도교육청 진로연계교육 자료집(2025) 재구성 · 학교별 남녀공학 여부와 모집 정원은 고입 기본계획과 학교 누리집에서 확인'))

P(2, '<div class="kicker">2. 전북특별자치도 고등학교 현황</div><h1 class="sec" style="font-size:18pt">비평준화 지역 일반고</h1>' +
  '<div class="grid g2" style="gap:3mm">' +
  schools('익산시 (읍·면)', 5, ['함열여고'], ['여산고', '익산고'], ['성일고', '함열고'], True) +
  schools('김제시', 8, ['*김제여고', '만경여고'], ['김제고', '김제서고', '덕암고', '동국대사범대학부속금산고'], ['만경고']) +
  schools('정읍시', 10, ['서영여고', '왕신여고', '정읍여고'], ['인상고', '정주고', '태인고', '호남고'], ['배영고', '신태인고', '정읍고']) +
  schools('남원시', 6, ['남원서진여고', '남원여고'], ['남원국악예술고', '인월고'], ['남원고', '성원고']) +
  schools('완주군', 3, ['한별고'], ['완주고', '전주예술고'], []) +
  schools('진안군', 3, [], ['마령고', '안천고', '*진안제일고'], []) +
  schools('무주군', 4, [], ['무주고', '무풍고', '설천고', '안성고'], []) +
  schools('장수군', 4, [], ['백화고', '산서고', '장수고', '한국마사고'], []) +
  schools('고창군', 5, [], ['고창북고', '영선고', '자유고', '해리고'], ['고창고']) +
  schools('부안군', 5, ['부안여고', '서림고'], ['백산고', '위도고'], ['부안고']) +
  schools('순창군', 3, [], ['동계고', '순창고', '*순창제일고'], []) +
  schools('임실군', 1, [], ['임실고'], []) +
  '</div>' + src('<b>자료</b> : 전북특별자치도교육청 진로연계교육 자료집(2025) 재구성 · 학교 수와 공학 구분은 원자료 표기를 따름'))

# 직업계고
voc = {'전주': 5, '군산': 2, '익산': 5, '김제': 2, '정읍': 3, '남원': 3, '완주': 2, '진안': 2, '장수': 1, '임실': 2, '고창': 2, '부안': 2, '무주': 0, '순창': 0}
vlist = [
 ('전주', [('전주공업고', 12), ('전주상업정보고', 8), ('전주생명과학고', 9), ('완산여고', 3), ('한국전통문화고', 1)]),
 ('군산', [('군산기계공업고', 6), ('군산여자상업고', 8)]),
 ('익산', [('이리공업고', 6), ('전북기계공업고', 13), ('원광보건고', 5), ('진경여고', 5), ('함열여고', 1)]),
 ('김제', [('김제농생명마이스터고', 5), ('덕암정보고', 8)]),
 ('정읍', [('정읍제일고', 3), ('칠보고', 1), ('글로벌학산고', 5)]),
 ('남원', [('남원용성고', 4), ('한국경마축산고', 2), ('남원제일고', 4)]),
 ('완주', [('전북하이텍고', 4), ('한국게임과학고', 4)]),
 ('진안', [('한국기술부사관고', 4), ('한국한방고', 2)]),
 ('장수', [('전북유니텍고', 2)]), ('임실', [('전북펫고', 1), ('한국치즈과학고', 2)]),
 ('고창', [('강호항공고', 8), ('영선고', 2)]), ('부안', [('전북베이커리고', 1), ('줄포자동차공업고', 2)]),
]
vc = ''.join(('<div style="background:#fff;border:1.4px solid var(--line);border-radius:3mm;padding:2mm 2.6mm"><div style="font-family:Jua;font-size:11.5pt;color:var(--pd)">%s%s</div>'
              '<div style="font-size:8.6pt;line-height:1.5">%s</div></div>') % (
    r, ' <span class="tiny" style="background:#2A2340;color:#fff;border-radius:2mm;padding:.1mm 1.4mm;font-family:Pretendard">우리 학교</span>' if r == '익산' else '',
    '<br>'.join('%s <span class="muted">(%d)</span>' % s for s in sl)) for r, sl in vlist)
P(2, '<div class="kicker">2. 전북특별자치도 고등학교 현황</div><h1 class="sec" style="font-size:18pt">나. 직업계고 <small class="muted" style="font-family:Pretendard;font-size:9.5pt">(특성화고 · 마이스터고 등 31곳)</small></h1>' +
  '<div class="grid" style="grid-template-columns:1.2fr 1fr;gap:4mm;align-items:start">'
  '<div class="box" style="padding:3mm">' + hexmap(voc, '#EE9A2E', '#FFF1DC', '') + '</div>'
  '<div class="box tint small"><h4>알아 두세요</h4><ul class="dot"><li>숫자는 지역의 직업계고 수예요.</li>'
  '<li>아래 학교 이름 옆 (괄호) 숫자는 원자료의 <b>모집 학급 수</b> 표기예요.</li>'
  '<li>직업계고는 <b>사는 지역과 관계없이</b> 도내 어디든 지원할 수 있는 경우가 많아요. 기숙사 여부도 함께 확인해요.</li></ul></div></div>'
  '<div class="grid g4 mt2" style="gap:2.4mm">' + vc + '</div>' +
  src('<b>자료</b> : 전북특별자치도교육청, 「2025 직업계고 진로 가이드북」 14쪽 재구성 · 학과·정원은 학교별 모집 요강 확인'), pid='ii_mapv')

vt = [
 ('전주', '전주공업고', '특성화고', '공립', '공업'), ('전주', '전주상업정보고', '특성화고', '공립', '상업'), ('전주', '전주생명과학고', '특성화고', '공립', '농업'),
 ('전주', '완산여고', '특성화고', '사립', '상업'), ('전주', '한국전통문화고', '일반고(전문계열)', '공립', '가사실업'),
 ('군산', '군산기계공업고', '마이스터고', '공립', '공업'), ('군산', '군산여자상업고', '특성화고', '공립', '상업'),
 ('익산', '이리공업고(가칭 국제에너지고)', '특성화고', '공립', '공업'), ('익산', '전북기계공업고', '마이스터고', '국립', '공업'),
 ('익산', '원광보건고', '특성화고', '사립', '가사실업 (농업△·상업△)'), ('익산', '진경여고', '특성화고', '사립', '가사실업 (상업△)'), ('익산', '함열여고', '일반고(전문계열)', '사립', '가사실업'),
 ('정읍', '정읍제일고', '특성화고', '공립', '농업 (공업△)'), ('정읍', '칠보고', '특성화고', '공립', '공업'), ('정읍', '글로벌학산고', '특성화고', '사립', '가사실업 (상업△)'),
 ('남원', '남원용성고', '특성화고', '공립', '농업 (공업△)'), ('남원', '한국경마축산고', '마이스터고', '공립', '농업'), ('남원', '남원제일고', '특성화고', '사립', '가사실업'),
 ('김제', '김제농생명마이스터고', '마이스터고', '공립', '농업'), ('김제', '덕암정보고', '특성화고', '사립', '가사실업 (공업△·상업△)'),
 ('완주', '전북하이텍고(가칭 수소에너지고)', '특성화고', '공립', '공업'), ('완주', '한국게임과학고', '특성화고', '사립', '공업'),
 ('진안', '한국기술부사관고', '특성화고', '공립', '공업'), ('진안', '한국한방고', '특성화고', '사립', '농업 (가사실업△)'),
 ('장수', '전북유니텍고', '특성화고', '공립', '공업 (가사실업△)'), ('임실', '전북펫고', '특성화고', '공립', '농업'), ('임실', '한국치즈과학고', '특성화고', '공립', '농업'),
 ('고창', '강호항공고', '특성화고', '사립', '공업 (상업△)'), ('고창', '영선고(가칭 전북인공지능고)', '특성화고', '사립', '상업 (농업△·공업△)'),
 ('부안', '전북베이커리고', '특성화고', '공립', '농업'), ('부안', '줄포자동차공업고', '특성화고', '공립', '공업'),
]
rows = ''
prev = None
for r, n, t, f, k in vt:
    rows += '<tr%s><td class="h">%s</td><td><b>%s</b></td><td>%s</td><td class="center">%s</td><td>%s</td></tr>' % (
        ' style="background:#FFF7E8"' if r == '익산' else '', r if r != prev else '', n, t, f, k)
    prev = r
P(2, '<div class="kicker">2. 전북특별자치도 고등학교 현황</div><h1 class="sec" style="font-size:17pt">2025학년도 전북 특성화고 · 마이스터고 한눈에 보기</h1>'
  '<table class="t compact" style="font-size:8.2pt;line-height:1.22"><tr><th style="width:10%">지역</th><th style="width:34%">학교명</th><th style="width:18%">유형</th><th style="width:9%">설립</th><th>중심 계열 <span style="font-weight:500">(△ 주변 계열)</span></th></tr>' + rows + '</table>' +
  src('<b>자료</b> : 전북특별자치도교육청, 「2025학년도 전북특별자치도 특성화고 · 마이스터고 지역별 안내」 재구성'))

# ---------- 고등학교 생활 Tip ----------
remember = [
 ('수업 시간 50분', '중학교보다 5분 길어요!', '#EE6F73'),
 ('원하는 과목 선택', '1학년은 공통과목, 2·3학년은 진로를 탐색한 뒤 선택과목을 들어요.', '#3194E0'),
 ('3년간 192학점', '1년에 교과 29학점 + 창의적 체험활동 3학점, 3년 6학기 동안 교과 174학점 + 창체 18학점 = 192학점을 이수해요.', '#EE9A2E'),
 ('학생마다 다른 시간표', '1학년 때는 시간표가 같지만 2·3학년은 필요한 과목을 골라 들어서 친구와 시간표가 달라요.', '#1FA796'),
 ('최소 성취수준 보장 지도', '학기 중 학업성취율이 40%에 이르지 못하면 보충 과정을 이수해야 해요.', '#7A68D9'),
 ('대학 진학 준비', '학교생활기록부가 대학 평가 자료가 돼요. 입학 후 모든 활동이 정말 중요해요.', '#5B4B8A'),
]
rc = ''.join(('<div class="card" style="padding:3mm 3.5mm;display:flex;gap:3mm;align-items:flex-start"><span class="num-badge" style="background:%s;flex:none">%d</span>'
              '<div><div style="font-family:Jua;font-size:12.5pt;color:%s">%s</div><div class="small">%s</div></div></div>') % (c, i + 1, c, a, b) for i, (a, b, c) in enumerate(remember))
early = [
 ('학교 환경과 시설', '건물 구조와 층별 배치(급식실, 보건실, 시청각실 등) · 교실과 교과 교실 위치 · 운동장, 강당 등 이용 방법'),
 ('학교 문화', '교훈, 역사, 전통 · 학생자치회, 동아리 · 축제와 행사 · 특색 교육 활동 · 학교가 추구하는 가치'),
 ('학교 구성원', '교장·교감 선생님, 학년별·교과별 담당 선생님 · 행정, 시설, 보안 담당자'),
 ('학교 교육과정', '고교학점제 · 교과(군) · 일과 시간과 수업 운영 방식 · 교과 평가 방식'),
 ('관계 맺기와 소통', '반·학년 친구와의 관계 · 선배와의 관계 · 선생님과의 관계'),
]
P(2, '<div class="tipflag" style="font-size:15pt">고등학교 생활 Tip</div>'
  '<div class="sub" style="margin-top:1mm"><span class="pill solid" style="font-family:Pretendard">Tip 1</span> 고등학교 생활, 이것만 기억해요!</div>'
  '<div class="grid g2" style="gap:3mm">' + rc + '</div>'
  '<div class="sub"><span class="pill solid" style="font-family:Pretendard">Tip 2</span> 고등학교 입학 초기에 알아야 할 것</div>'
  '<table class="t small"><tr><th style="width:24%">구분</th><th>살펴볼 내용</th></tr>' + ''.join('<tr><td class="h">%s</td><td>%s</td></tr>' % r for r in early) + '</table>' +
  '<div class="mt2">' + talk('입학하면 학교 한 바퀴<br>‘탐험’부터 해 보자!', 'guide_girl', 20, 'l', True) + '</div>', pid='ii_life')

# ---------- 3. 일반고 미리보기 ----------
bar = ''
for lab, v, c in [('교과학습발달상황', 240, '#1FA796'), ('출결', 30, '#3194E0'), ('봉사활동', 15, '#EE9A2E'), ('행동특성·창체', 15, '#EE6F73')]:
    bar += '<div style="width:%.2f%%;background:%s;color:#fff;font-size:8pt;font-weight:700;display:flex;flex-direction:column;justify-content:center;align-items:center;line-height:1.15;padding:1mm 0">%s<span style="font-family:Jua;font-size:11pt">%d</span></div>' % (v / 3, c, lab if v > 20 else '', v)
P(2, sec('3', '일반고 미리보기') +
  '<div class="sub">가. 특징</div><div class="grid g3">' +
  ''.join('<div class="card top"><div style="font-family:Jua;font-size:20pt;color:var(--pc)">%s</div><div class="small">%s</div></div>' % x for x in [
      ('첫째', '교과, 창의적 체험활동, 진로 연계 활동 등을 통해 <b>다양한 진로</b>를 모색해요.'),
      ('둘째', '진로 희망에 따라 <b>대학과 전공</b>을 선택해 진학해요.'),
      ('셋째', '취업을 희망하는 학생에게는 <b>직업 위탁 과정</b> 등 직업교육 기회를 제공해요.')]) + '</div>'
  '<div class="sub">나. 선발 기준</div>'
  '<div class="grid g2"><div class="card"><span class="pill solid">평준화 지역</span><p class="small mt1">중학교 <b>내신 성적</b>으로 선발해요.</p></div>'
  '<div class="card"><span class="pill solid" style="background:#3194E0">비평준화 지역</span><p class="small mt1"><b>내신 성적 100%</b> 또는 자기주도학습전형으로 선발해요. 학교장의 요청과 교육감 승인에 따라 함께 실시할 수 있어요.</p></div></div>'
  '<div class="sub">다. 중학교 내신 성적은 300점 만점!</div>'
  '<div style="display:flex;border-radius:3mm;overflow:hidden;height:15mm">' + bar + '</div>'
  '<div style="display:flex;justify-content:space-between" class="tiny muted mt1"><span>0</span><span>교과 240 + 출결 30 + 봉사 15 + 행동특성 및 종합의견·창의적 체험활동 15 = <b style="color:#2A2340">300점</b></span><span>300</span></div>'
  '<p class="small mt1">이 내신 성적을 바탕으로 <b>석차 백분율</b>을 계산해요. 교과 점수가 80%를 차지하지만, 출결과 봉사·행동특성도 점수에 들어간다는 것을 잊지 마세요.</p>' +
  '<div class="mt2">' + talk('지각·결석 하나도<br>내신에 들어가!<br>성실함이 실력이야.', 'pencil_girl', 20, 'l', True) + '</div>' +
  src('<b>자료</b> : 전북특별자치도교육청 고등학교 입학전형 기본계획(2025) 재구성 · 반영 비율과 산출 방식은 해당 학년도 기본계획 확인'), pid='ii_gen')

P(2, ws('일반고 미리보기',
  '<div class="mt1">' + talk('관심 있는 학교의 <b>누리집</b>과 <b>학교알리미</b>를 방문해 살펴본 뒤 써 보세요!', 'guide_girl', 18, 'l', True) + '</div>' +
  q(1, '1지망 고등학교는 어디인가요? 학교가 있는 곳도 써 주세요.') + wbox(11, '<span class="small muted">지역 : &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 학교명 :</span>') +
  q(2, '2지망 고등학교는 어디인가요? 학교가 있는 곳도 써 주세요.') + wbox(11, '<span class="small muted">지역 : &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 학교명 :</span>') +
  q(3, '1지망, 2지망 고등학교의 1학년 학급 수와 반별 학생 수를 써 주세요.') +
  '<div class="grid g2 mt1"><div class="wbox" style="height:15mm;padding:2mm 3mm"><span class="pill">1지망</span><span class="small muted"> 학급 수 : &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 반별 학생 수 :</span></div><div class="wbox" style="height:15mm;padding:2mm 3mm"><span class="pill">2지망</span><span class="small muted"> 학급 수 : &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 반별 학생 수 :</span></div></div>' +
  q(4, '1지망 고등학교의 특색 있는 동아리를 찾아 한 가지 소개해 주세요.') + wlines(17) +
  q(5, '2지망 고등학교의 특색 있는 동아리를 찾아 한 가지 소개해 주세요.') + wlines(17) +
  q(6, '활동 결과를 친구들과 이야기 나눠 보세요.') + share() +
  '<div class="qrrow mt2" style="justify-content:flex-end;gap:6mm">' + qr('https://www.schoolinfo.go.kr', '학교알리미', 15) + qr('https://m.site.naver.com/1ChDl', '탐구활동 참고 자료', 15) + '</div>'), pid='ii_gen_ws')

# ---------- 4. 특수목적고 미리보기 ----------
P(2, sec('4', '특수목적고 미리보기') +
  '<div class="grid" style="grid-template-columns:1fr 1.35fr;gap:4mm;align-items:center">' +
  talk('자율형 사립고는 특목고가 아니라 <b>자율고</b>야. 학교 운영의 자율성이 보장되고 학교의 특성이 뚜렷한 편이지. 이 책에서는 이해를 돕기 위해 함께 다룰게!', 'guide_girl', 26, 'l', True) +
  '<div class="box tint small"><h4>특목고의 종류</h4><ul class="dot"><li><b>과학고</b> : 과학 인재 양성 — 수학·과학에 두각을 보이는 학생</li><li><b>외국어고</b> : 외국어에 능한 인재 양성 — 외국어 특기 학생</li>'
  '<li><b>국제고</b> : 국제 전문 인재 양성</li><li><b>예술고 · 체육고</b> : 예술인·체육인 양성</li></ul></div></div>'
  '<div class="sub">가. 특징</div><div class="grid g3">' +
  ''.join('<div class="card top"><div style="font-family:Jua;font-size:18pt;color:var(--pc)">%s</div><b>%s</b><div class="small mt1">%s</div></div>' % x for x in [
      ('첫째', '특정한 목적을 가진 학교', '특정 분야에 뛰어난 인재를 선발해 교육해요. 흔히 ‘특목고’라고 줄여 불러요.'),
      ('둘째', '교육과정을 자율적으로 운영', '심화 과목으로 전공 적합성을 드러낼 수 있고, 수준 높은 교내 대회와 자율적인 교육과정으로 실력이 자라요.'),
      ('셋째', '전북에는 과학고, 외국어고, 체육고가 있어요', '과학고는 수학·과학, 외국어고는 외국어 특기 학생이 주로 지원해요.')]) + '</div>'
  '<div class="box dash mt3 small" style="display:flex;gap:3mm;align-items:flex-start"><span class="pill solid" style="flex:none">참고</span><span>「초·중등교육법 시행령」 제90조는 <b>마이스터고</b>도 특수목적고의 한 갈래로 분류하지만, 이 책에서는 이해를 돕기 위해 직업계고({{ii_voc}}쪽)에서 따로 다뤄요.</span></div>' +
  src('<b>자료</b> : 「초·중등교육법 시행령」 제90조(특수목적고등학교) · 전북특별자치도교육청 진로연계교육 자료(2025) 재구성'), pid='ii_sp')

elig = [
 ('공통', '가. 전북특별자치도 소재 중학교 졸업 예정자<br>나. 중학교 졸업자로서 전북특별자치도에 거주하는 자<br>다. 중학교 졸업자와 같은 수준의 학력이 있다고 인정되는 자로서 전북에 거주하는 자<br>라. 중학교 학구로 인해 다른 시·도에서 공부한 자로서 전북에 거주하는 자<br>마. 다른 시·도 특성화중학교 및 자율중학교 졸업 예정자로서 전북에 거주하는 자'),
 ('전북과학고', '바. 전북 혁신도시 이전 기관 종사자의 자녀(지원자의 현 거주지와 관계없음)<br>사. 관계 교육감이 협의해 정한 지역인 광주광역시교육청 소속 중학교 졸업(예정)자'),
 ('전북외국어고', '바. 외국어고가 없는 광역시·도 소재 중학교 졸업(예정)자<br>사. 전북 혁신도시 이전 기관 종사자의 자녀(지원자의 현 거주지와 관계없음)<br>아. 그 밖에 기본계획의 지원 자격에 해당하는 자'),
 ('전주 상산고<br><span class="tiny">(자율형 사립고)</span>', '국내 중학교 졸업 예정자 및 중학교 졸업자, 중학교 졸업자와 같은 수준의 학력이 인정되는 자'),
]
P(2, '<div class="kicker">4. 특수목적고 미리보기</div>' + sub('나. 지원 자격', '선발 기준은 학교마다 달라요') +
  '<table class="t small" style="line-height:1.5"><tr><th style="width:20%">구분</th><th>지원 자격</th></tr>' + ''.join('<tr><td class="h">%s</td><td>%s</td></tr>' % r for r in elig) + '</table>'
  '<div class="mt2">' + talk('전형 방법과 일정은 학교마다 달라!<br>꼭 <b>학교 누리집의 입학 안내</b>에서 확인해 줘.', 'guide_girl', 20, 'l', True) + '</div>'
  '<div class="grid g2 mt2">'
  '<div class="box tint"><h4>입학 안내</h4><div class="qrrow">' + qr('https://m.site.naver.com/1Bo24', '전북과학고', 17) + qr('https://m.site.naver.com/1Bo2p', '전북외국어고', 17) + qr('https://m.site.naver.com/1Bo2B', '상산고', 17) + '</div></div>'
  '<div class="box tint"><h4>학교 · 학과 소개</h4><div class="qrrow">' + qr('https://m.site.naver.com/1Bo5q', '전북과학고<br>특징과 이점', 17) + qr('https://m.site.naver.com/1Bo5k', '전북외고<br>학과 소개', 17) + qr('https://m.site.naver.com/1Bo4Z', '상산고<br>학과 소개', 17) + '</div></div></div>'
  '<p class="small mt2 center"><b>다음 쪽 활동을 하기 전에</b> 위 QR코드와 연결된 페이지를 먼저 살펴보세요!</p>' +
  src('<b>자료</b> : 전북특별자치도 고등학교 입학전형 기본계획(2025) 재구성'))

P(2, ws('특수목적고 미리보기',
  '<p class="small muted mt1">앞쪽에 있는 누리집과 블로그를 방문해 본 뒤 작성하세요.</p>' +
  q(1, '지원하고 싶은 특수목적고(또는 자율형 사립고)를 하나 고르고 그 이유를 써 보세요.') + wbox(24, '<div class="small muted">학교 : &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 학과 :</div><div class="small muted mt1">이유 :</div>') +
  q(2, '희망 학교의 특색 있는 교육 활동과 입학 후 하고 싶은 활동을 써 보세요.') + wbox(26, '<div class="small muted">특색 있는 교육 활동 :</div><div class="small muted" style="margin-top:8mm">입학 후 활동 계획 :</div>') +
  q(3, '지원하고 싶은 특수목적고의 입학 전형을 찾아 써 보세요.') +
  '<table class="t small mt1"><tr><td class="h" style="width:30%">① 모집 인원<br><span class="tiny">(희망 학과 정원)</span></td><td></td></tr><tr><td class="h">② 전형 방법 및 제출 서류</td><td style="height:13mm"></td></tr>'
  '<tr><td class="h">③ 원서 접수 · 합격자 발표</td><td></td></tr><tr><td class="h">④ 진학을 위해 내가 해야 할 일<br><span class="tiny">(중3 과정)</span></td><td style="height:13mm"></td></tr><tr><td class="h">⑤ 친구들과 함께 계획 수정하기</td><td style="height:11mm"></td></tr></table>' +
  q(4, '활동 결과를 친구들과 이야기 나눠 보세요.') + share()), pid='ii_sp_ws')

# ---------- 5. 직업계고 미리보기 ----------
P(2, sec('5', '직업계고 미리보기') +
  '<div class="sub">가. 특징</div><div class="grid g3">' +
  ''.join('<div class="card top" style="border-top-color:#EE9A2E"><div style="font-family:Jua;font-size:18pt;color:#EE9A2E">%s</div><div class="small">%s</div></div>' % x for x in [
      ('첫째', '직업생활에 필요한 핵심 기초 능력과 <b>실습 위주의 산업 수요 맞춤형</b> 교육과정을 운영해요.'),
      ('둘째', '직업계고 출신 전문 인력 채용, 공공기관 고졸 채용 확대 등 <b>취업 기회</b>가 열려 있어요.'),
      ('셋째', '대학 진학 때 재직자 특별전형, 국비 연수 등 <b>일하면서 배울 수 있는</b> 기회가 넓어져요.')]) + '</div>'
  '<div class="grid g2 mt3">'
  '<div class="card" style="background:#FFF1DC;border:0"><div style="font-family:Jua;font-size:16pt;color:#B86E10">특성화고</div><p class="small">특정 분야의 인재 양성을 목적으로 하는 학교예요. 학생 개개인의 소질과 적성에 맞는 교육으로 우수한 인재를 기르고, 좋은 일자리에 취업할 수 있도록 지원해요.</p></div>'
  '<div class="card" style="background:#FFF1DC;border:0"><div style="font-family:Jua;font-size:16pt;color:#B86E10">마이스터고 <span style="font-size:10.5pt">(산업수요 맞춤형고)</span></div><p class="small">미래 유망 분야의 기술 인재를 일찍 기르기 위해, 특화된 산업 수요와 연계해 <b>예비 마이스터</b>를 양성하는 학교예요.</p></div></div>'
  '<div class="sub">나. 선발 기준</div>'
  '<div class="grid g2"><div class="box small"><h4>특성화고</h4><ul class="dot"><li>학교별로 전형 방법을 다양하게 해 필요한 인재를 선발해요.</li><li>교육감 승인을 받아 <b>전국 단위</b>로 모집할 수 있어요.</li><li>내신은 3학년 2학기 중간고사(졸업생은 기말고사)까지 반영해요.</li></ul></div>'
  '<div class="box small"><h4>마이스터고</h4><ul class="dot"><li>학교별 다양한 전형 · 전국 단위 모집 가능</li><li>특정 분야의 특기나 경력이 있는 학생을 우대할 수 있어요.</li><li>일부 학교는 <b>면접</b>으로 적성과 진로 계획을 평가해요.</li><li>내신 반영 시기는 학교별 요강을 꼭 확인해요.</li></ul></div></div>' +
  src('<b>자료</b> : 교육부 직업계고 포털 하이파이브(www.hifive.go.kr) · 전북특별자치도 고등학교 입학전형 기본계획(2025) 재구성'), pid='ii_voc')

credit_m = [
 ('기본', '학과 내', '① 세부전공 코스형', '학과 교육과정 안에서 인력양성 유형에 따라 <b>다양한 세부 전공(코스)</b>을 선택·이수'),
 ('', '', '② 후학습 지원형', '선취업·후학습에 대비해 <b>기초학력 보장</b>을 위한 과목 학점 확대 및 교과 선택 기회 제공'),
 ('', '학과 간', '③ 타학과 융합형', '학과 전공과 관련 있거나 학생이 원하는 <b>다른 학과 과목 선택</b> 기회 제공'),
 ('', '', '④ 부전공 이수형', '다른 학과 과목을 <b>심화 이수</b>(예: 24학점 이상)'),
 ('선택', '학교 간', '⑤ 1:1 매칭형', '인접한 <b>두 학교 간</b> 공동교육과정 운영'),
 ('', '', '⑥ 연합캠퍼스형', '지역 내 <b>여러 학교 간</b> 공동교육과정, 공동 실습소 활용'),
 ('', '학교 밖', '⑦ 학교 밖 연계형', '지역·국외 <b>산업체, 대학</b>의 교육 프로그램과 시설 활용'),
 ('', '', '⑧ 블렌디드 학습형', '<b>원격 수업 + 학교 밖 체험 + 학교 안 수업</b>을 섞어 운영'),
]
cm = ''
for i, (a, b, c, d) in enumerate(credit_m):
    cm += '<tr>'
    if a: cm += '<td class="h" rowspan="4">%s<br>모형</td>' % a
    if b: cm += '<td class="h" rowspan="2" style="background:#FFF8EC">%s</td>' % b
    cm += '<td><b>%s</b></td><td>%s</td></tr>' % (c, d)
P(2, '<div class="kicker">5. 직업계고 미리보기</div>' + sub('다. 직업계고 학점제') +
  '<p class="small">학생이 진로(직업) 희망에 따라 과정(과목)을 선택·이수하고, 누적 학점이 기준에 이르면 졸업을 인정받는 제도예요.</p>'
  '<table class="t small mt1" style="line-height:1.4"><tr><th colspan="2" style="width:22%">구분</th><th style="width:24%">운영 모형</th><th>내용</th></tr>' + cm + '</table>'
  '<div class="grid mt2" style="grid-template-columns:1.1fr 1fr;gap:4mm">'
  '<div class="box line"><span class="tipflag" style="font-size:11pt;margin-bottom:1mm">대입 정보 Tip!</span><h4>재직자 특별전형 지원 자격</h4><ul class="dot small">'
  '<li>특성화고, 마이스터고 등을 졸업하고 <b>산업체에서 3년 이상</b> 근무한 사람</li><li>일반고 졸업 후 근무 경력 3년 이상인 사람도 지원할 수 있는 대학이 있어요.</li><li>4대 보험 가입 사업체 재직자 기준</li></ul></div>'
  '<div class="box tint"><h4>더 알아보기</h4><div class="grid g2" style="gap:2mm">' +
  qr('https://www.hifive.go.kr/', '직업계고 정보<br>(교육부 하이파이브)', 15) +
  qr('https://www.jbe.go.kr/job/board/view.jbe?boardId=BBS_0000172&menuCd=DOM_000001402005000000&paging=ok&startPage=1&searchOperation=AND&dataSid=723905', '직업계고 정보<br>(전북교육청)', 15) +
  qr('https://www.hifive.go.kr/front/bbs/bbsList.do?bbs_id=2051&rootMenuId=02&menuId=020501__01', '직업계고 학점제', 15) +
  qr('https://work.mma.go.kr/caisBYIS/main.do', '산업지원 병역일터', 15) + '</div></div></div>' +
  src('<b>자료</b> : 교육부·한국직업능력연구원, 직업계고 학점제 운영 모형 안내(하이파이브) 재구성'))

P(2, ws('직업계고 미리보기',
  q(1, '취업을 위해 준비하고 싶은 전공 분야를 써 보세요.') + wlines(14) +
  q(2, '지원하고 싶은 직업계고를 하나 고르고 그 이유를 써 보세요.') + wbox(22, '<div class="small muted">학교 : &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 학과 :</div><div class="small muted mt1">이유 :</div>') +
  q(3, '희망 학교의 특색 있는 교육 활동과 입학 후 하고 싶은 활동을 써 보세요.') + wbox(24, '<div class="small muted">특색 있는 교육 활동 :</div><div class="small muted" style="margin-top:7mm">입학 후 활동 계획 :</div>') +
  q(4, '지원하고 싶은 직업계고의 입학 전형을 찾아 써 보세요.') +
  '<table class="t small mt1"><tr><td class="h" style="width:30%">① 모집 인원<br><span class="tiny">(희망 학과 정원)</span></td><td></td></tr><tr><td class="h">② 전형 방법 및 제출 서류</td><td style="height:12mm"></td></tr>'
  '<tr><td class="h">③ 원서 접수 · 합격자 발표</td><td></td></tr><tr><td class="h">④ 진학을 위해 내가 해야 할 일<br><span class="tiny">(중3 과정)</span></td><td style="height:12mm"></td></tr><tr><td class="h">⑤ 친구들과 함께 계획 수정하기</td><td style="height:10mm"></td></tr></table>' +
  q(5, '활동 결과를 친구들과 이야기 나눠 보세요.') + share()), pid='ii_voc_ws')

# ---------- 고교학점제 Tip ----------
road = [('교육과정', '학생 수요를 반영한 교육과정', '#F2A33A'), ('수강 신청', '진로·학업 설계 지도를 통한 과목 선택', '#9CC43E'), ('수업', '학생 참여형 수업, 미이수 예방 지도', '#3DB7A8'), ('평가', '수업과 연계한 과정 중심 평가, 성취평가', '#5D8FD6'),
        ('미이수', '보충 이수 지원', '#E86A7A'), ('이수', '이수 기준 도달', '#F08C96'), ('학점 취득', '이수 기준 도달 시 학점 취득', '#8B6CC9'), ('졸업', '학점 기준의 졸업 요건 설정', '#3EAA62')]
rd = ''.join('<div style="background:#fff;border-radius:3mm;border:1.4px solid var(--line);overflow:hidden;text-align:center"><div style="background:%s;color:#fff;font-family:Jua;font-size:11.5pt;padding:1mm 0">%d. %s</div><div class="tiny" style="padding:1.6mm 1.5mm;line-height:1.35;min-height:11mm">%s</div></div>' % (c, i + 1, a, b) for i, (a, b, c) in enumerate(road))
P(2, '<div class="tipflag" style="font-size:15pt">고등학교 생활 Tip · 고교학점제</div>'
  '<p>학생이 <b>기초 소양과 기본 학력</b>을 바탕으로 진로·적성에 따라 과목을 선택·이수하고, 이수 기준에 도달한 과목에 학점을 받아 <b>누적 학점이 기준에 이르면 졸업</b>하는 제도예요. 2025학년도 고등학교 1학년부터 전면 시행되었어요.</p>'
  '<div class="sub">고교학점제의 특징</div><div class="grid g3">'
  '<div class="card top"><h4>교육과정</h4><p class="small">3년 동안 이수할 총 학점, 꼭 이수할 학점, 자유롭게 고를 학점이 정해져요.<br>· 학생 수요 반영(수요 조사, 수강 신청)<br>· 진로·학업 설계 지도<br>· 최소 성취 보장 지도</p></div>'
  '<div class="card top"><h4>평가 제도</h4><p class="small">성취기준에 따라 평가하고, 정해진 성취수준에 못 미치면 보충 학습 기회를 줘서 성장을 도와요.</p></div>'
  '<div class="card top"><h4>졸업 제도</h4><p class="small">출석 일수로 진급·졸업하던 방식에서 벗어나 <b>이수한 학점</b>을 기준으로 졸업을 결정해요.</p></div></div>'
  '<div class="sub">고교학점제의 이수 로드맵</div><div class="grid g4" style="gap:2.5mm">' + rd + '</div>'
  '<div class="grid mt2" style="grid-template-columns:1.25fr 1fr;gap:4mm">'
  '<div class="box line"><h4>책임교육 – 최소 성취수준 보장</h4><p class="small">각 과목의 수업이 끝났을 때 기대하는 지식·기능·태도에 최소한으로 도달한 정도를 <b>학업성취율 40%</b>로 정했어요.</p>'
  '<table class="t tiny mt1" style="line-height:1.35"><tr><td class="h" style="width:22%">기준</td><td>과목 이수 = 출석률 2/3 이상 + 학업성취율 40% 이상</td></tr><tr><td class="h">학기 중</td><td>미도달 예방 지도</td></tr><tr><td class="h">학기 말</td><td>미도달 학생 보충 지도</td></tr><tr><td class="h">성적</td><td>보충 이수에 참여하면 성취도 E (참여하지 않으면 I)</td></tr></table></div>'
  '<div><table class="t small c"><tr><th>성취율</th><th>성취도</th><th>이수</th></tr>' +
  ''.join('<tr><td>%s</td><td><b>%s</b></td>%s</tr>' % (a, b, c) for a, b, c in [('90% 이상', 'A', '<td rowspan="5">이수</td>'), ('80~90% 미만', 'B', ''), ('70~80% 미만', 'C', ''), ('60~70% 미만', 'D', ''), ('40~60% 미만', 'E', ''), ('40% 미만', 'I', '<td style="color:#E0403F;font-weight:700">미이수</td>')]) +
  '</table><p class="tiny muted mt1">※ 2025학년도 고1부터 1학점 = 50분 × 16회<br>※ 봉사활동은 진로 탐구, 동아리, 자치활동과 연계해 운영</p></div></div>'
  '<div class="qrrow mt1" style="justify-content:flex-start;gap:6mm">' + qr('https://jbecredit.kr/?&cpath=%2Foffice&&cpath=%2Foffice', '고교학점제 더 알아보기<br>(전북)', 14) + qr('https://seoulhsc.sen.go.kr/fus/MI000000000000001022/html/cont0010v.do', '고교학점제 더 알아보기<br>(서울)', 14) + qr('https://www.hscredit.kr', '고교학점제 지원센터', 14) + '</div>' +
  src('<b>자료</b> : 교육부·한국교육개발원 고교학점제 지원센터(www.hscredit.kr) · 전북 고교학점제 지원센터 안내 재구성'), pid='ii_credit')
