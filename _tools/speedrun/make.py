"""스피드런 타임라인 도식 빌드: python3 _tools/speedrun/make.py [--preview DIR]

사이클 축 위에 각 스피드런의 주요 시점을 인게임 아이콘으로 찍습니다 (도면이 아니라 시간표라 타일 격자 없음).
- specs.py 의 RUNS 를 _includes/sr/<이름>.svg 로 씁니다.
- 페이지에서는 <div class="cyc-wrap" markdown="0">{% include sr/<이름>.svg %}</div>
- bands: (시작 사이클, 끝 사이클, 라벨, 색 키)   색 키: research / dig / build / make / space / alert
- marks: (사이클, 아이콘, 한글, 영문, 층)   층: 1·2·3 = 축 위 (높을수록 위), -1·-2 = 축 아래
- bands 다섯째 값 1 = 둘째 줄 (겹치는 단계)
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
ICON_DIR = os.path.join(ROOT, 'assets', 'img', 'icons')
sys.path.insert(0, HERE)
from specs import RUNS  # noqa

BAND = {'research': '#5b8def', 'dig': '#c08a4a', 'build': '#7fd36b', 'make': '#f6c445',
        'space': '#b58cf0', 'alert': '#e8615a'}
W, X0, X1 = 1000, 70, 950
TRACK = 285
LEVEL_Y = {3: 75, 2: 135, 1: 195, -1: 430, -2: 495}
R = 20


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def build(r, base):
    N = r['cycles']
    H = 570
    X = lambda c: X0 + (X1 - X0) * c / N
    o = ['<svg class="cyc-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" '
         'aria-label="%s" font-family="Noto Sans KR, sans-serif">' % (W, H, esc(r['title']))]
    o.append('<rect width="%d" height="%d" fill="#11131f"/>' % (W, H))
    o.append('<text x="20" y="24" fill="#e9ecf8" font-size="15" font-weight="700">%s</text>' % esc(r['title']))
    o.append('<text x="%d" y="24" fill="#a9b0d0" font-size="12" text-anchor="end">%s</text>' % (W - 20, esc(r['note'])))
    # 단계 띠
    for bd in r['bands']:
        a, b, lab, k = bd[:4]
        yy = TRACK + 12 + 28 * (bd[4] if len(bd) > 4 else 0)
        o.append('<rect x="%g" y="%d" width="%g" height="22" rx="4" fill="%s" fill-opacity="0.85"/>' % (
            X(a), yy, X(b) - X(a), BAND[k]))
        o.append('<text x="%g" y="%d" fill="#11131f" font-size="12" font-weight="700" text-anchor="middle">%s</text>' % (
            (X(a) + X(b)) / 2, yy + 16, esc(lab)))
    # 사이클 축
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#e9ecf8" stroke-width="3"/>' % (X0, TRACK, X1, TRACK))
    step = 1 if N <= 10 else 5
    minor = 0.25 if N <= 5 else 1
    c = 0.0
    while c <= N + 1e-9:
        major = abs(c / step - round(c / step)) < 1e-9
        o.append('<line x1="%g" y1="%d" x2="%g" y2="%d" stroke="#e9ecf8" stroke-width="%g"/>' % (
            X(c), TRACK - (9 if major else 4), X(c), TRACK + (0 if not major else 0), 2 if major else 1))
        if major:
            o.append('<text x="%g" y="%d" fill="#e9ecf8" font-size="12" text-anchor="middle">%s</text>' % (
                X(c), TRACK + 84, ('사이클 %d' % c) if c == 0 else '%d' % c))
        c += minor
    # 끝 표시
    o.append('<text x="%g" y="%d" fill="#f6c445" font-size="13" font-weight="700" text-anchor="end">%s</text>' % (
        X1, TRACK + 104, esc(r['finish'])))
    # 시점
    for cyc, icon, ko, en, lv in r['marks']:
        x, y = X(cyc), LEVEL_Y[lv]
        y_line_end = y + R + (34 if lv > 0 else 0)
        if lv > 0:
            o.append('<line x1="%g" y1="%g" x2="%g" y2="%d" stroke="#6b7290" stroke-width="1.5" stroke-dasharray="3 3"/>' % (x, y + R + 30, x, TRACK))
        else:
            o.append('<line x1="%g" y1="%d" x2="%g" y2="%g" stroke="#6b7290" stroke-width="1.5" stroke-dasharray="3 3"/>' % (x, TRACK + 90, x, y - R - 2))
        o.append('<circle cx="%g" cy="%d" r="4.5" fill="#f6c445"/>' % (x, TRACK))
        o.append('<circle cx="%g" cy="%g" r="%d" fill="#262b45" stroke="#7fd36b" stroke-width="2"/>' % (x, y, R + 3))
        if icon:
            o.append('<image href="%s%s.png" x="%g" y="%g" width="%d" height="%d"/>' % (base, icon, x - R, y - R, 2 * R, 2 * R))
        anc, tx = 'middle', x
        if x > W - 90:
            anc, tx = 'end', x + R + 3
        elif x < 90:
            anc, tx = 'start', x - R - 3
        o.append('<text x="%g" y="%g" fill="#e9ecf8" font-size="12.5" font-weight="700" text-anchor="%s" '
                 'paint-order="stroke" stroke="#11131f" stroke-width="4">%s</text>' % (tx, y + R + 16, anc, esc(ko)))
        if en:
            o.append('<text x="%g" y="%g" fill="#a9b0d0" font-size="10.5" text-anchor="%s" '
                     'paint-order="stroke" stroke="#11131f" stroke-width="3">%s</text>' % (tx, y + R + 29, anc, esc(en)))
    o.append('</svg>')
    return '\n'.join(o), {m[1] for m in r['marks'] if m[1]}


args = sys.argv[1:]
preview = args[args.index('--preview') + 1] if '--preview' in args else None
out = os.path.join(ROOT, '_includes', 'sr')
os.makedirs(out, exist_ok=True)
for r in RUNS:
    s, icons = build(r, '{{ site.baseurl }}/assets/img/icons/')
    open(os.path.join(out, r['name'] + '.svg'), 'w').write(s + '\n')
    miss = [i for i in icons if not os.path.exists(os.path.join(ICON_DIR, i + '.png'))]
    if miss:
        print('아이콘 없음:', r['name'], miss)
    if preview:
        os.makedirs(preview, exist_ok=True)
        p, _ = build(r, 'file://' + ICON_DIR + '/')
        open(os.path.join(preview, r['name'] + '.svg'), 'w').write(p)
    print('wrote', r['name'])
