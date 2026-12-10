# -*- coding: utf-8 -*-
# 사용법: python3 -I src/build.py  (진로연계자료집_원광여중 폴더에서 실행)
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
G = {}
exec(open(os.path.join(HERE, 'core.py'), encoding='utf-8').read(), G)

PAGES = []  # dict(part, body, kind, id)
def P(part, body, kind='normal', pid=None, cls=''):
    PAGES.append(dict(part=part, body=body, kind=kind, id=pid, cls=cls))
G['P'] = P

for f in ['c0_front.py', 'c1_me.py', 'c2_preview.py', 'c3_deep.py', 'c4_draw.py', 'c5_career.py', 'c6_end.py']:
    exec(open(os.path.join(HERE, f), encoding='utf-8').read(), G)

# 쪽번호 계산 (표지 = 1쪽, 번호는 표시하지 않음)
ids = {}
for i, p in enumerate(PAGES):
    if p['id']:
        ids[p['id']] = i + 1

def fill_refs(s):
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(ids.get(m.group(1), '??')), s)

PARTS = G['PARTS']
TABPOS = {1: 40, 2: 74, 3: 108, 4: 142, 5: 176}
TABTXT = {1: '나 알아보기', 2: '미리보기', 3: '톺아보기', 4: '그려보기', 5: '진로 돋보기'}
out = []
for i, p in enumerate(PAGES):
    no = i + 1
    part = p['part']
    body = fill_refs(p['body'])
    cls = 'page p%d %s %s' % (part, p['kind'], p['cls'])
    if p['kind'] in ('cover', 'back'):
        out.append('<section class="%s">%s</section>' % (cls, body))
        continue
    extra = ''
    if part:
        extra += '<div class="tab" style="top:%dmm">%s</div>' % (TABPOS[part], TABTXT[part])
    if p['kind'] == 'normal':
        extra += ('<div class="runhead"><span>나를 알고 · 미래를 그리고 · 고교를 선택하다</span><b>%s</b></div>'
                  % (PARTS[part]['name'] if part else '원광여자중학교 진로연계교육'))
    even = (no % 2 == 0)
    extra += ('<div class="foot %s"><span class="no">%d</span><span>원광여자중학교 3학년 진로연계교육 워크북</span></div>'
              % ('even' if even else '', no))
    out.append('<section class="%s">%s%s</section>' % (cls, extra, body))

doc = ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">'
       '<title>나를 알고 미래를 그리고 고교를 선택하다 - 원광여자중학교 진로연계 자료집</title>'
       '<meta name="viewport" content="width=device-width,initial-scale=1">'
       '<style>%s</style></head><body>%s</body></html>') % (G['CSS'] + G.get('EXTRA_CSS', ''), '\n'.join(out))
fn = os.path.join(ROOT, '원광여중_진로연계자료집_초안.html')
open(fn, 'w', encoding='utf-8').write(doc)
print('pages:', len(PAGES), 'ids:', ids)
