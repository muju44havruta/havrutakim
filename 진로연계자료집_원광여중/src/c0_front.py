# -*- coding: utf-8 -*-
# 표지, 여는 글, 차례
EXTRA_CSS = r"""
.cover{padding:0;background:#FFF8EE}
.cover .tag{position:absolute;left:20mm;top:20mm;font-family:'Jua';font-size:12pt;color:#5B4B8A;background:#fff;border:2px solid #5B4B8A;border-radius:10mm;padding:1mm 5mm}
.cover .title{position:absolute;left:20mm;top:40mm;font-family:'Jua';font-size:46pt;line-height:1.22;color:#2A2340}
.cover .title span{display:inline-block;position:relative;z-index:1}
.cover .title span:after{content:'';position:absolute;left:-1.5mm;right:-1.5mm;bottom:2.5mm;height:6.5mm;z-index:-1;border-radius:3mm}
.cover .title .a:after{background:#FFC9C6}.cover .title .b:after{background:#D9D2FF}.cover .title .c:after{background:#BFEDE5}
.cover .subt{position:absolute;left:21mm;top:106mm;font-family:'GowunBatang';font-weight:700;font-size:13.5pt;color:#5B4B8A}
.cover .who{position:absolute;left:20mm;right:20mm;bottom:22mm;display:flex;justify-content:space-between;align-items:flex-end}
.cover .who .nm{font-size:12pt;background:#fff;border-radius:4mm;padding:3.5mm 6mm;border:2px solid #2A2340;font-weight:600}
.cover .school{font-family:'GowunBatang';font-weight:700;font-size:20pt;color:#2A2340;text-align:right;line-height:1.3}
.cover .school small{display:block;font-family:'Pretendard';font-size:9pt;font-weight:600;color:#8A859B;letter-spacing:.5px}
.howto .it{display:flex;gap:4mm;align-items:flex-start;background:#fff;border-radius:4mm;padding:3.5mm 4mm;border:1.6px solid var(--line)}
.howto .ic{flex:none;width:13mm;height:13mm;border-radius:4mm;display:flex;align-items:center;justify-content:center}
.toc2 .row{display:flex;align-items:stretch;gap:4mm;margin-bottom:3.2mm}
.toc2 .num{flex:none;width:20mm;border-radius:4mm;color:#fff;font-family:'Jua';font-size:26pt;display:flex;align-items:center;justify-content:center}
.toc2 .body{flex:1;background:#fff;border-radius:4mm;padding:3mm 5mm;border:1.6px solid var(--line)}
.toc2 .body h3{font-family:'Jua';font-weight:400;font-size:15pt;display:flex;justify-content:space-between}
.toc2 .body h3 em{font-style:normal;font-size:12pt}
.toc2 .body p{font-size:8.9pt;color:var(--ink2);line-height:1.5}
"""

COVER_SVG = r"""
<svg viewBox="0 0 210 297" width="210mm" height="297mm" style="position:absolute;left:0;top:0">
 <defs>
  <linearGradient id="road" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#EE6F73"/><stop offset=".5" stop-color="#7A68D9"/><stop offset="1" stop-color="#1FA796"/></linearGradient>
 </defs>
 <circle cx="196" cy="18" r="40" fill="#FFE58F" opacity=".7"/>
 <circle cx="-6" cy="290" r="46" fill="#FFC9C6" opacity=".55"/>
 <circle cx="186" cy="140" r="7" fill="#BFEDE5"/>
 <circle cx="16" cy="134" r="4" fill="#D9D2FF"/>
 <!-- 길 -->
 <path d="M -10 262 C 40 262, 52 228, 86 220 S 132 214, 134 186 S 150 150, 196 146 L 230 140" fill="none" stroke="#2A2340" stroke-width="15" stroke-linecap="round" opacity=".08"/>
 <path d="M -10 258 C 40 258, 52 224, 86 216 S 132 210, 134 182 S 150 146, 196 142 L 230 136" fill="none" stroke="url(#road)" stroke-width="11" stroke-linecap="round"/>
 <path d="M -10 258 C 40 258, 52 224, 86 216 S 132 210, 134 182 S 150 146, 196 142 L 230 136" fill="none" stroke="#fff" stroke-width="1.1" stroke-dasharray="4 4"/>
 <!-- 1. 나 : 하트 핀 -->
 <g transform="translate(40 232)">
  <path d="M0 0 C-9 -10,-9 -22,0 -26 C9 -22,9 -10,0 0Z" fill="#EE6F73"/>
  <circle cx="0" cy="-16" r="5.5" fill="#fff"/>
  <path d="M0 -13.2 C-3.5 -15.5,-3.2 -19,-1.4 -19.4 C-.6 -19.6,0 -19,0 -18.4 C0 -19,.6 -19.6,1.4 -19.4 C3.2 -19,3.5 -15.5,0 -13.2Z" fill="#EE6F73"/>
  <rect x="-13" y="4" width="26" height="8" rx="4" fill="#fff" stroke="#EE6F73" stroke-width=".8"/>
  <text x="0" y="9.7" font-family="Jua" font-size="5.2" text-anchor="middle" fill="#B9474C">나를 알고</text>
 </g>
 <!-- 2. 미래 : 별 핀 -->
 <g transform="translate(110 198)">
  <path d="M0 0 C-9 -10,-9 -22,0 -26 C9 -22,9 -10,0 0Z" fill="#7A68D9"/>
  <circle cx="0" cy="-16" r="5.5" fill="#fff"/>
  <path d="M0 -21 L1.5 -17.6 L5 -17.4 L2.3 -15.1 L3.2 -11.7 L0 -13.6 L-3.2 -11.7 L-2.3 -15.1 L-5 -17.4 L-1.5 -17.6Z" fill="#7A68D9"/>
  <rect x="-16" y="4" width="32" height="8" rx="4" fill="#fff" stroke="#7A68D9" stroke-width=".8"/>
  <text x="0" y="9.7" font-family="Jua" font-size="5.2" text-anchor="middle" fill="#5443B0">미래를 그리고</text>
 </g>
 <!-- 3. 고교 : 학교 -->
 <g transform="translate(170 138)">
  <rect x="-15" y="-20" width="30" height="20" rx="1.5" fill="#fff" stroke="#1FA796" stroke-width="1.4"/>
  <path d="M-18 -19 L0 -31 L18 -19Z" fill="#1FA796"/>
  <rect x="-1.2" y="-41" width="1.2" height="11" fill="#2A2340"/>
  <path d="M0 -41 L8 -38.5 L0 -36Z" fill="#EE6F73"/>
  <circle cx="0" cy="-23.5" r="3" fill="#FFE58F" stroke="#1FA796" stroke-width=".8"/>
  <rect x="-11" y="-14" width="5" height="5" rx=".8" fill="#BFEDE5"/><rect x="6" y="-14" width="5" height="5" rx=".8" fill="#BFEDE5"/>
  <rect x="-3" y="-11" width="6" height="11" rx="1" fill="#1FA796"/>
  <rect x="-22" y="4" width="44" height="8" rx="4" fill="#fff" stroke="#1FA796" stroke-width=".8"/>
  <text x="0" y="9.7" font-family="Jua" font-size="5.2" text-anchor="middle" fill="#13786B">고교를 선택하다</text>
 </g>
 <!-- 반짝이 -->
 <g fill="#EE9A2E"><path d="M150 100 l1.4 3.6 3.6 1.4 -3.6 1.4 -1.4 3.6 -1.4 -3.6 -3.6 -1.4 3.6 -1.4z"/><path d="M70 184 l1 2.6 2.6 1 -2.6 1 -1 2.6 -1 -2.6 -2.6 -1 2.6 -1z"/><path d="M190 196 l1 2.6 2.6 1 -2.6 1 -1 2.6 -1 -2.6 -2.6 -1 2.6 -1z"/></g>
 <!-- 나침반 -->
 <g transform="translate(160 66)" opacity=".95">
  <circle r="15" fill="#fff" stroke="#2A2340" stroke-width="1.6"/>
  <circle r="11.5" fill="none" stroke="#D9D5E4" stroke-width=".8" stroke-dasharray="1 1.6"/>
  <path d="M0 -10 L3 0 L0 10 L-3 0Z" fill="#EE6F73"/><path d="M0 10 L3 0 L-3 0Z" fill="#7A68D9"/>
  <circle r="1.6" fill="#2A2340"/>
  <text y="-16.8" font-family="Jua" font-size="4" text-anchor="middle" fill="#2A2340">N</text>
 </g>
</svg>
"""

P(0, COVER_SVG + """
<div class="tag">2026 진로연계교육 워크북</div>
<div class="title"><span class="a">나를 알고</span><br><span class="b">미래를 그리고</span><br><span class="c">고교를 선택하다</span></div>
<div class="subt">중학교 3학년, 나만의 길을 찾아가는 첫걸음</div>
<div class="who">
  <div class="nm">3학년 &nbsp;&nbsp;&nbsp;&nbsp;반 &nbsp;&nbsp;&nbsp;&nbsp;번 &nbsp;&nbsp;이름 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</div>
  <div class="school"><small>WONKWANG GIRLS' MIDDLE SCHOOL</small>원광여자중학교</div>
</div>
""", kind='cover', pid='cover')

ICON = {
 'read': '<svg width="8mm" height="8mm" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M3 5h6a3 3 0 013 3v12a2 2 0 00-2-2H3z"/><path d="M21 5h-6a3 3 0 00-3 3v12a2 2 0 012-2h7z"/></svg>',
 'pen': '<svg width="8mm" height="8mm" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><path d="M4 20l4-1L19 8l-3-3L5 16z"/><path d="M14 7l3 3"/></svg>',
 'talk': '<svg width="8mm" height="8mm" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"><path d="M4 5h16v11H10l-5 4v-4H4z"/></svg>',
 'qr': '<svg width="8mm" height="8mm" viewBox="0 0 24 24" fill="#fff"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="3" height="3"/><rect x="18" y="18" width="3" height="3"/></svg>',
}

P(0, """
<div class="kicker">여는 글</div>
<h1 class="sec" style="font-size:24pt">지금의 나에게서 시작하는 진로 여행</h1>
<div class="grid" style="grid-template-columns:1.25fr 1fr;gap:6mm;margin-top:4mm">
<div style="font-size:10.8pt;line-height:1.9">
<p>중학교 3학년은 처음으로 <span class="hl">‘내가 다닐 학교’를 스스로 고르는</span> 시기예요. 어느 고등학교에 가느냐는 앞으로 3년 동안 무엇을 배우고, 누구와 어울리고, 어떤 꿈을 키울지를 정하는 일이기도 하지요.</p>
<p>그런데 막상 고르려고 하면 막막해요. 일반고·특목고·직업계고는 무엇이 다른지, 고교학점제는 무엇인지, 내 성적과 적성으로 어디를 가야 할지…. 이 워크북은 그 물음에 하나씩 답해 가도록 만든 <b>나만의 길잡이</b>입니다.</p>
<p>정답을 외우는 책이 아니라 <b>나를 들여다보고, 정보를 찾아보고, 친구와 이야기 나누는 책</b>이에요. 빈칸을 채우다 보면 마지막 쪽에서 ‘나의 진로 지도’가 완성될 거예요.</p>
</div>
<div>""" + talk('천천히,<br>나답게,<br>한 쪽씩 채워 가 보자!', 'guide_girl', 36, 'r', True) + """</div>
</div>
<div class="sub mt3">이 책은 이렇게 활용해요</div>
<div class="grid g2 howto">
 <div class="it"><div class="ic" style="background:#7A68D9">""" + ICON['read'] + """</div><div><b>읽어 보기</b><br><span class="small">고교 유형, 입시 제도, 고교학점제 등 꼭 필요한 정보를 그림과 표로 정리했어요.</span></div></div>
 <div class="it"><div class="ic" style="background:#EE6F73">""" + ICON['pen'] + """</div><div><b>탐구활동</b><br><span class="small">활동지 머리띠가 있는 쪽은 직접 쓰는 쪽이에요. 정답보다 ‘나의 생각’이 중요해요.</span></div></div>
 <div class="it"><div class="ic" style="background:#1FA796">""" + ICON['talk'] + """</div><div><b>함께 나누기</b><br><span class="small">활동 끝의 ‘나의 소감 · 친구의 소감’ 칸에서 서로의 생각을 들어 보세요.</span></div></div>
 <div class="it"><div class="ic" style="background:#EE9A2E">""" + ICON['qr'] + """</div><div><b>QR 찾아보기</b><br><span class="small">휴대전화 카메라로 QR코드를 비추면 검사·학교 안내·교육과정 누리집으로 연결돼요.</span></div></div>
</div>
<div class="box tint mt3 small" style="--pl:#FFF4C7"><b>알려 드려요</b> &nbsp;이 자료의 입시·교육과정 정보는 <b>2025~2026학년도 공개 자료</b>를 바탕으로 했어요. 고입 전형 일정과 학교별 모집 요강은 해마다 바뀔 수 있으니, 원서를 쓰기 전에는 반드시 <b>전북특별자치도교육청 고입 기본계획</b>과 <b>지원할 학교 누리집</b>에서 최신 내용을 확인하세요.</div>
""", pid='intro')

P(0, """
<div class="kicker">차례</div>
<h1 class="sec" style="font-size:24pt;margin-bottom:6mm">이 책의 구성</h1>
<div class="toc2">
 <div class="row p1"><div class="num" style="background:#EE6F73">Ⅰ</div><div class="body"><h3>‘나’ 알아보기<em style="color:#EE6F73">{{p1}}</em></h3><p>중3 진로 결정의 과정 · 나에게 묻다(20문 20답) · 나를 설명하다 · 나, 꿈꾸다 · 나, 시작하다(진로심리검사) · 고등학교 선택 Tip</p></div></div>
 <div class="row p2"><div class="num" style="background:#1FA796">Ⅱ</div><div class="body"><h3>고등학교 미리보기<em style="color:#1FA796">{{p2}}</em></h3><p>전북특별자치도 고등학교 유형과 현황(지도) · 고등학교 생활 Tip · 일반고 · 특수목적고 · 직업계고 미리보기 · 고교학점제</p></div></div>
 <div class="row p3"><div class="num" style="background:#7A68D9">Ⅲ</div><div class="body"><h3>고등학교 톺아보기<em style="color:#7A68D9">{{p3}}</em></h3><p>2022 개정 교육과정과 5등급 내신 · 일과표와 시간표 · 일반고 · 특수목적고 · 직업계고 톺아보기 · 공부 · 성적 관리 · 수능 Tip</p></div></div>
 <div class="row p4"><div class="num" style="background:#3194E0">Ⅳ</div><div class="body"><h3>고등학교 그려보기<em style="color:#3194E0">{{p4}}</em></h3><p>고등학교 1년 살이(연간 교육 활동) · 내가 다닐 고등학교 그려보기</p></div></div>
 <div class="row p5"><div class="num" style="background:#EE9A2E">Ⅴ</div><div class="body"><h3>‘나’의 진로 돋보기<em style="color:#EE9A2E">{{p5}}</em></h3><p>대입 미리 보기 · 취업 미리 보기 · 슬기로운 중3 생활(스터디 플래너, 독서, 노래, 영화)</p></div></div>
 <div class="row"><div class="num" style="background:#5B4B8A;font-size:15pt">마무리</div><div class="body"><h3>마스터 활동 · 정답 · 참고 자료<em style="color:#5B4B8A">{{master}}</em></h3><p>지금까지의 활동을 한 장에 정리하는 ‘나의 진로 지도’, 확인 문제 정답, 자료 출처와 바로가기</p></div></div>
</div>
""", pid='toc')
