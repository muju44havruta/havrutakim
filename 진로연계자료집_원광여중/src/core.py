# -*- coding: utf-8 -*-
# 원광여중 진로연계 자료집 - 공통 디자인 시스템(CSS)과 조판 도우미
import qrcode, html

PARTS = {
    0: dict(name='', color='#5B4B8A', light='#F1EEFA', deep='#3B2F63'),
    1: dict(name="Ⅰ ‘나’ 알아보기", color='#EE6F73', light='#FFEDEB', deep='#B9474C'),
    2: dict(name='Ⅱ 고등학교 미리보기', color='#1FA796', light='#DDF4F0', deep='#13786B'),
    3: dict(name='Ⅲ 고등학교 톺아보기', color='#7A68D9', light='#EEEBFF', deep='#5443B0'),
    4: dict(name='Ⅳ 고등학교 그려보기', color='#3194E0', light='#E2F0FC', deep='#1E6AA8'),
    5: dict(name="Ⅴ ‘나’의 진로 돋보기", color='#EE9A2E', light='#FFF1DC', deep='#B86E10'),
}

CSS = r"""
@font-face{font-family:'Pretendard';font-weight:400;src:url(assets/fonts/Pretendard-Regular.woff2) format('woff2')}
@font-face{font-family:'Pretendard';font-weight:500;src:url(assets/fonts/Pretendard-Medium.woff2) format('woff2')}
@font-face{font-family:'Pretendard';font-weight:600;src:url(assets/fonts/Pretendard-SemiBold.woff2) format('woff2')}
@font-face{font-family:'Pretendard';font-weight:700;src:url(assets/fonts/Pretendard-Bold.woff2) format('woff2')}
@font-face{font-family:'Pretendard';font-weight:800;src:url(assets/fonts/Pretendard-ExtraBold.woff2) format('woff2')}
@font-face{font-family:'Jua';src:url(assets/fonts/Jua.woff2) format('woff2')}
@font-face{font-family:'NanumPen';src:url(assets/fonts/NanumPen.woff2) format('woff2')}
@font-face{font-family:'GowunBatang';font-weight:700;src:url(assets/fonts/GowunBatang-Bold.woff2) format('woff2')}
@page{size:A4;margin:0}
:root{--ink:#2A2340;--ink2:#555068;--mute:#8A859B;--line:#D9D5E4;--paper:#FFFDF8;--butter:#FFE58F;--pc:#5B4B8A;--pl:#F1EEFA;--pd:#3B2F63}
*{box-sizing:border-box;margin:0;padding:0}
html{background:#8E8A99}
body{font-family:'Pretendard',sans-serif;color:var(--ink);font-size:10.4pt;line-height:1.62;word-break:keep-all;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;margin:8mm auto;background:var(--paper);position:relative;overflow:hidden;padding:17mm 17mm 20mm 17mm;page-break-after:always;break-after:page;box-shadow:0 2px 14px rgba(0,0,0,.25)}
@media print{html{background:none}.page{margin:0;box-shadow:none}}
.p0{--pc:#5B4B8A;--pl:#F1EEFA;--pd:#3B2F63}
.p1{--pc:#EE6F73;--pl:#FFEDEB;--pd:#B9474C}
.p2{--pc:#1FA796;--pl:#DDF4F0;--pd:#13786B}
.p3{--pc:#7A68D9;--pl:#EEEBFF;--pd:#5443B0}
.p4{--pc:#3194E0;--pl:#E2F0FC;--pd:#1E6AA8}
.p5{--pc:#EE9A2E;--pl:#FFF1DC;--pd:#B86E10}
/* 책 옆면 인덱스 탭 */
.tab{position:absolute;right:0;width:9mm;height:30mm;background:var(--pc);border-radius:3mm 0 0 3mm;color:#fff;font-family:'Jua';font-size:13pt;display:flex;align-items:center;justify-content:center;writing-mode:vertical-rl;letter-spacing:1px}
.runhead{position:absolute;top:7.5mm;left:17mm;right:17mm;display:flex;justify-content:space-between;font-size:8pt;color:var(--mute);letter-spacing:.3px}
.runhead b{color:var(--pc);font-weight:700}
.foot{position:absolute;bottom:8mm;left:17mm;right:17mm;display:flex;justify-content:space-between;align-items:center;font-size:8pt;color:var(--mute)}
.foot .no{font-family:'Jua';font-size:12pt;color:#fff;background:var(--pc);min-width:9mm;height:9mm;border-radius:50%;display:flex;align-items:center;justify-content:center}
.foot.even{flex-direction:row-reverse}
/* 제목 */
h1.sec{font-family:'Jua';font-weight:400;font-size:21pt;line-height:1.25;color:var(--ink);display:flex;align-items:center;gap:3mm;margin-bottom:1.5mm}
h1.sec .n{display:inline-flex;align-items:center;justify-content:center;width:11mm;height:11mm;border-radius:3.5mm;background:var(--pc);color:#fff;font-size:17pt;flex:none}
.lead{color:var(--ink2);font-size:10.2pt;margin:0 0 5mm 14mm}
.sub{font-family:'Jua';font-size:14.5pt;color:var(--pd);margin:5mm 0 2.5mm;display:flex;align-items:center;gap:2mm}
.sub:before{content:'';width:3mm;height:3mm;border-radius:50%;background:var(--pc);box-shadow:4.5mm 0 0 var(--pl);margin-right:4.5mm}
.sub small{font-family:'Pretendard';font-size:9pt;color:var(--mute);font-weight:500;margin-left:2mm}
.kicker{display:inline-block;font-family:'Jua';font-size:10.5pt;color:var(--pc);background:var(--pl);border-radius:20mm;padding:.6mm 4mm;margin-bottom:2mm}
.hl{background:linear-gradient(transparent 58%,var(--butter) 58%);font-weight:700}
.c{color:var(--pd);font-weight:700}
.muted{color:var(--mute)}
.small{font-size:8.8pt}
.tiny{font-size:7.8pt}
.center{text-align:center}
.mt1{margin-top:2mm}.mt2{margin-top:4mm}.mt3{margin-top:6mm}.mb1{margin-bottom:2mm}.mb2{margin-bottom:4mm}
p+p{margin-top:1.6mm}
ul.dot{list-style:none}
ul.dot li{position:relative;padding-left:4.2mm;margin:.6mm 0}
ul.dot li:before{content:'';position:absolute;left:.6mm;top:2.2mm;width:1.7mm;height:1.7mm;border-radius:50%;background:var(--pc)}
ul.chk{list-style:none}
ul.chk li{position:relative;padding-left:6mm;margin:1mm 0}
ul.chk li:before{content:'';position:absolute;left:0;top:1.2mm;width:3.6mm;height:3.6mm;border:1.6px solid var(--pc);border-radius:1mm;background:#fff}
/* 상자들 */
.box{background:#fff;border:1.6px solid var(--line);border-radius:4mm;padding:4mm 5mm}
.box.tint{background:var(--pl);border-color:transparent}
.box.line{border-color:var(--pc)}
.box.dash{border:1.8px dashed var(--pc);background:#fff}
.box h4,.card h4{font-family:'Jua';font-weight:400;font-size:12.5pt;color:var(--pd);margin-bottom:1.2mm}
.grid{display:grid;gap:4mm}
.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
.card{background:#fff;border-radius:4mm;padding:4mm;border:1.6px solid var(--line);position:relative}
.card.top{border-top:2.4mm solid var(--pc)}
.pill{display:inline-block;border-radius:10mm;padding:.2mm 2.6mm;font-size:8.4pt;font-weight:700;background:var(--pl);color:var(--pd)}
.pill.solid{background:var(--pc);color:#fff}
.tipflag{display:inline-flex;align-items:center;gap:2mm;font-family:'Jua';font-size:13pt;color:#fff;background:var(--pc);border-radius:2.5mm;padding:.8mm 4mm;margin-bottom:2.5mm}
/* 표 */
table.t{width:100%;border-collapse:separate;border-spacing:0;font-size:9.4pt;line-height:1.45;background:#fff;border-radius:3mm;overflow:hidden;border:1.4px solid var(--line)}
table.t th{background:var(--pc);color:#fff;font-weight:700;padding:1.8mm 2mm;text-align:center}
table.t td{padding:1.7mm 2.4mm;border-top:1px solid var(--line);vertical-align:middle}
table.t td+td,table.t th+th{border-left:1px solid var(--line)}
table.t tr td.h{background:var(--pl);font-weight:700;color:var(--pd);text-align:center}
table.t.zebra tr:nth-child(even) td{background:#FBFAFE}
table.t.c td{text-align:center}
table.t.compact td{padding:1.05mm 2.2mm}
table.t.compact th{padding:1.4mm 2mm}
table.tt{width:100%;border-collapse:collapse;font-size:8.6pt;line-height:1.25;background:#fff;table-layout:fixed}
table.tt th{background:var(--pc);color:#fff;font-weight:700;padding:1.4mm 0;border:1px solid #fff}
table.tt td{border:1px solid var(--line);text-align:center;height:9.6mm;padding:.5mm}
table.tt td.r{background:var(--pl);font-family:'Jua';color:var(--pd);font-size:10pt;width:9mm}
table.tt td.ca{background:#FFF4C7}
/* 쓰기 칸 */
.write{border-bottom:1.3px dotted #B9B3C9;height:8.6mm}
.wbox{background:#fff;border:1.4px solid var(--line);border-radius:3mm;position:relative}
.lines{background-image:repeating-linear-gradient(transparent 0,transparent 7.6mm,#CFC9DC 7.6mm,#CFC9DC 7.9mm);background-position:0 1.5mm}
.q{display:flex;gap:2.5mm;align-items:flex-start;font-weight:700;margin-top:3.2mm}
.q .qn{flex:none;width:6.6mm;height:6.6mm;border-radius:50%;background:var(--pc);color:#fff;font-family:'Jua';font-weight:400;font-size:10.5pt;display:flex;align-items:center;justify-content:center;margin-top:.2mm}
.blank{display:inline-block;min-width:26mm;border-bottom:1.4px solid var(--ink2);margin:0 1mm;height:5mm;vertical-align:-1mm}
/* 활동지 머리띠 */
.ws-head{display:flex;align-items:center;justify-content:space-between;background:var(--pc);color:#fff;border-radius:4mm 4mm 0 0;padding:3mm 5mm}
.ws-head .tt1{font-family:'Jua';font-size:16pt;display:flex;align-items:center;gap:2.5mm}
.ws-head .tt1 i{font-style:normal;font-size:9pt;background:#fff;color:var(--pd);border-radius:10mm;padding:.3mm 2.4mm;font-family:'Pretendard';font-weight:800}
.ws-head .who{font-size:9pt;background:rgba(255,255,255,.18);border-radius:2mm;padding:1mm 3mm}
.ws-body{border:1.8px solid var(--pc);border-top:0;border-radius:0 0 4mm 4mm;padding:2mm 5mm 5mm;background:#fff}
/* 말풍선 + 캐릭터 */
.talk{display:flex;align-items:flex-end;gap:2mm}
.talk img{flex:none;mix-blend-mode:multiply}
.bubble{position:relative;background:#fff;border:2px solid var(--pc);border-radius:6mm;padding:3mm 4.5mm;font-family:'NanumPen';font-size:15.5pt;line-height:1.28;color:var(--ink)}
.bubble.fill{background:var(--pl);border-color:var(--pl)}
.bubble:after{content:'';position:absolute;left:-3.2mm;bottom:5mm;width:5mm;height:5mm;background:inherit;border-left:2px solid var(--pc);border-bottom:2px solid var(--pc);transform:rotate(45deg)}
.bubble.fill:after{border-color:var(--pl)}
.bubble.r:after{left:auto;right:-3.2mm;transform:rotate(-135deg)}
.pen{font-family:'NanumPen';font-size:14.5pt;line-height:1.2}
/* QR */
.qr{display:flex;flex-direction:column;align-items:center;gap:1mm;text-align:center}
.qr .qbox{background:#fff;border:1.6px solid var(--line);border-radius:3mm;padding:1.6mm}
.qr svg{display:block}
.qr span{font-size:8.2pt;font-weight:700;line-height:1.3;color:var(--ink2)}
.qrrow{display:flex;justify-content:space-around;gap:3mm;flex-wrap:wrap}
/* 출처 */
.src{position:absolute;left:17mm;right:17mm;bottom:18.5mm;font-size:7.4pt;color:var(--mute);border-top:1px solid var(--line);padding-top:1.2mm;line-height:1.4}
.src b{color:var(--ink2)}
sup.fn{font-size:6.8pt;color:var(--pd);font-weight:800;margin-left:.3mm}
/* 흐름도 */
.flow{display:flex;align-items:stretch;gap:2mm}
.flow .st{flex:1;background:#fff;border:1.6px solid var(--line);border-radius:3mm;padding:2.5mm;text-align:center}
.flow .ar{display:flex;align-items:center;color:var(--pc);font-weight:800;font-size:14pt}
.num-badge{display:inline-flex;width:7mm;height:7mm;border-radius:50%;background:var(--pc);color:#fff;font-family:'Jua';align-items:center;justify-content:center;font-size:11pt}
/* 간지(파트 표지) */
.divider{padding:0;display:flex;flex-direction:column;background:var(--pl)}
.divider .big{position:absolute;right:-6mm;top:20mm;font-family:'Jua';font-size:260pt;line-height:1;color:var(--pc);opacity:.14}
.divider .inner{position:relative;margin:62mm 22mm 0 22mm}
.divider .pno{font-family:'Jua';font-size:18pt;color:#fff;background:var(--pc);display:inline-block;padding:1mm 6mm;border-radius:10mm}
.divider h1{font-family:'Jua';font-weight:400;font-size:44pt;line-height:1.15;margin:6mm 0 6mm;color:var(--ink)}
.divider .intro{font-size:11.5pt;line-height:1.9;color:var(--ink2);background:#fff;border-radius:5mm;padding:6mm 7mm;box-shadow:0 2mm 0 var(--pc)}
.divider .toc{margin-top:9mm}
.divider .toc div{display:flex;align-items:center;gap:3mm;font-family:'Jua';font-size:13.5pt;padding:2mm 0;border-bottom:1.5px dashed rgba(0,0,0,.12)}
.divider .toc div span{color:var(--pc);width:8mm}
.divider .toc div em{margin-left:auto;font-style:normal;color:var(--mute);font-size:11pt}
"""

def esc(s):
    return html.escape(s)

def qr_svg(url, size_mm=22, color='#2A2340'):
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    path = ''.join('M%d %dh1v1h-1z' % (x, y) for y in range(n) for x in range(n) if m[y][x])
    return ('<svg viewBox="0 0 %d %d" width="%smm" height="%smm" shape-rendering="crispEdges">'
            '<path d="%s" fill="%s"/></svg>') % (n, n, size_mm, size_mm, path, color)

def qr(url, label, size=20):
    return '<a class="qr" href="%s"><div class="qbox">%s</div><span>%s</span></a>' % (esc(url), qr_svg(url, size), label)

def talk(text, img='guide_girl', w=30, side='l', fill=False, extra=''):
    im = '<img src="assets/img/%s.png" style="width:%smm">' % (img, w)
    b = '<div class="bubble%s%s" %s>%s</div>' % (' fill' if fill else '', ' r' if side == 'r' else '', extra, text)
    return '<div class="talk">%s%s</div>' % ((im + b) if side == 'l' else (b + im), '')

def q(n, text):
    return '<div class="q"><span class="qn">%s</span><span>%s</span></div>' % (n, text)

def wlines(h_mm, extra=''):
    return '<div class="wbox lines" style="height:%smm;margin-top:1.8mm;%s"></div>' % (h_mm, extra)

def wbox(h_mm, inner='', extra=''):
    return '<div class="wbox" style="height:%smm;margin-top:1.8mm;padding:2.5mm 3.5mm;%s">%s</div>' % (h_mm, extra, inner)

def ws(title, body, tag='탐구활동', who=True):
    w = '<span class="who">3학년 &nbsp;&nbsp;&nbsp;반 &nbsp;&nbsp;&nbsp;번 &nbsp;이름 : &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</span>' if who else ''
    return ('<div class="ws-head"><div class="tt1"><i>%s</i>%s</div>%s</div><div class="ws-body">%s</div>') % (tag, title, w, body)

def share(h=32):
    return ('<div class="grid g2 mt1"><div><div class="pill">나의 활동 소감</div>%s</div>'
            '<div><div class="pill">친구의 활동 소감</div>%s</div></div>') % (wlines(24), wlines(24))

def sec(n, title, lead=''):
    s = '<h1 class="sec"><span class="n">%s</span>%s</h1>' % (n, title)
    if lead:
        s += '<p class="lead">%s</p>' % lead
    return s

def sub(t, small=''):
    return '<div class="sub">%s%s</div>' % (t, ('<small>%s</small>' % small) if small else '')

def src(t):
    return '<div class="src">%s</div>' % t

def timetable(rows, head=('월', '화', '수', '목', '금'), rowh=None, hl=()):
    h = '<table class="tt"><tr><th style="width:9mm"></th>' + ''.join('<th>%s</th>' % x for x in head) + '</tr>'
    for i, r in enumerate(rows):
        h += '<tr><td class="r">%d</td>' % (i + 1)
        for c in r:
            cls = ' class="ca"' if c in hl else ''
            st = ' style="height:%smm"' % rowh if rowh else ''
            h += '<td%s%s>%s</td>' % (cls, st, c)
        h += '</tr>'
    return h + '</table>'
