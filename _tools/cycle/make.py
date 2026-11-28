"""고리(선순환) 도식 빌드: python3 _tools/cycle/make.py [--preview DIR]

동식물 자원 고리를 인게임 아이콘 + 화살표로 그립니다 (도면이 아니라 흐름도라 타일 격자 없음).
- specs.py 의 DIAGRAMS 를 _includes/cyc/<이름>.svg 로 씁니다.
- 페이지에서는 <div class="cyc-wrap" markdown="0">{% include cyc/<이름>.svg %}</div>
- 노드: (id, x, y, 아이콘, 한글, 영문, 종류)  종류: loop(고리) / out(남는 것) / in(밖에서 넣는 것)
- 화살표: (from, to, 라벨, 종류)  종류: loop / out / in
"""
import math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from specs import DIAGRAMS  # noqa

COL = {'loop': '#7fd36b', 'out': '#f6c445', 'in': '#60d4e8'}
BOX = {'loop': '#262b45', 'out': '#3a3424', 'in': '#1f3440'}
R_ICON = 30   # 아이콘 반지름 (60px)
PAD = 46      # 화살표가 노드에서 떨어지는 거리


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def build(d, base):
    W, H = d['size']
    nodes = {n[0]: n for n in d['nodes']}
    o = ['<svg class="cyc-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" '
         'role="img" aria-label="%s" font-family="Noto Sans KR, sans-serif">' % (W, H, esc(d['title']))]
    o.append('<defs>')
    for k, c in COL.items():
        o.append('<marker id="ah-%s-%s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
                 'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="%s"/></marker>' % (d['name'], k, c))
    o.append('</defs>')
    o.append('<rect width="%d" height="%d" fill="#11131f"/>' % (W, H))
    if d.get('center'):
        cx, cy, txt, sub = d['center']
        o.append('<text x="%g" y="%g" fill="#7fd36b" font-size="20" font-weight="700" text-anchor="middle">%s</text>' % (cx, cy, esc(txt)))
        if sub:
            o.append('<text x="%g" y="%g" fill="#a9b0d0" font-size="12" text-anchor="middle">%s</text>' % (cx, cy + 18, esc(sub)))
    # 화살표 (노드 아래 층)
    labels = []
    for e in d['edges']:
        a, b, lab, kind = e[:4]
        bend = e[4] if len(e) > 4 else 0
        x1, y1 = nodes[a][1], nodes[a][2]
        x2, y2 = nodes[b][1], nodes[b][2]
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        # 노드 이름표가 아이콘 아래에 있어서, 아래쪽으로 드나드는 화살표는 더 띄움
        ps = PAD + (30 * uy if uy > 0.3 else 0)
        pe = PAD + (-30 * uy if uy < -0.3 else 0)
        sx, sy = x1 + ux * ps, y1 + uy * ps
        ex, ey = x2 - ux * pe, y2 - uy * pe
        mx, my = (sx + ex) / 2 - uy * bend, (sy + ey) / 2 + ux * bend
        dash = ' stroke-dasharray="7 5"' if kind != 'loop' else ''
        w = 4 if kind == 'loop' else 2.5
        if bend:
            path = 'M%g %g Q%g %g %g %g' % (sx, sy, 2 * mx - (sx + ex) / 2, 2 * my - (sy + ey) / 2, ex, ey)
        else:
            path = 'M%g %g L%g %g' % (sx, sy, ex, ey)
        o.append('<path d="%s" fill="none" stroke="%s" stroke-width="%g"%s marker-end="url(#ah-%s-%s)"/>' % (
            path, COL[kind], w, dash, d['name'], kind))
        if lab:
            labels.append((mx, my, lab, kind))
    # 노드
    for nid, x, y, icon, ko, en, kind in d['nodes']:
        o.append('<circle cx="%g" cy="%g" r="%g" fill="%s" stroke="%s" stroke-width="2.5"%s/>' % (
            x, y, R_ICON + 8, BOX[kind], COL[kind], ' stroke-dasharray="5 4"' if kind != 'loop' else ''))
        if icon:
            o.append('<image href="%s%s.png" x="%g" y="%g" width="%d" height="%d"/>' % (
                base, icon, x - R_ICON, y - R_ICON, 2 * R_ICON, 2 * R_ICON))
        o.append('<text x="%g" y="%g" fill="#e9ecf8" font-size="14" font-weight="700" text-anchor="middle" '
                 'paint-order="stroke" stroke="#11131f" stroke-width="4">%s</text>' % (x, y + R_ICON + 26, esc(ko)))
        if en:
            o.append('<text x="%g" y="%g" fill="#a9b0d0" font-size="11" text-anchor="middle" '
                     'paint-order="stroke" stroke="#11131f" stroke-width="3">%s</text>' % (x, y + R_ICON + 41, esc(en)))
    # 화살표 라벨 (맨 위 층)
    for mx, my, lab, kind in labels:
        lines = lab.split('\n')
        wd = max(sum(13 if ord(ch) > 0x2fff else 7.4 for ch in s) for s in lines) + 16
        ht = 17 * len(lines) + 6
        o.append('<rect x="%g" y="%g" width="%g" height="%g" rx="6" fill="#11131f" stroke="%s" stroke-width="1.2"/>' % (
            mx - wd / 2, my - ht / 2, wd, ht, COL[kind]))
        for i, s in enumerate(lines):
            o.append('<text x="%g" y="%g" fill="%s" font-size="12.5" font-weight="700" text-anchor="middle">%s</text>' % (
                mx, my - ht / 2 + 16 + 17 * i, COL[kind], esc(s)))
    # 범례
    lx, ly = 14, H - 14
    for k, t in (('loop', '고리'), ('in', '밖에서 넣음'), ('out', '남는 것')):
        o.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="3"%s/>' % (
            lx, ly - 4, lx + 22, ly - 4, COL[k], '' if k == 'loop' else ' stroke-dasharray="5 4"'))
        o.append('<text x="%g" y="%g" fill="#a9b0d0" font-size="11.5">%s</text>' % (lx + 28, ly, t))
        lx += 110
    o.append('<text x="%g" y="%g" fill="#6c7397" font-size="10.5" text-anchor="end">%s · 아이콘 © Klei Entertainment</text>' % (
        W - 12, H - 12, esc(d.get('basis', ''))))
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    args = sys.argv[1:]
    preview = args[args.index('--preview') + 1] if '--preview' in args else None
    out = os.path.join(ROOT, '_includes', 'cyc')
    os.makedirs(out, exist_ok=True)
    for d in DIAGRAMS:
        missing = [n[3] for n in d['nodes'] if n[3] and not os.path.exists(os.path.join(ROOT, 'assets/img/icons', n[3] + '.png'))]
        if missing:
            print('아이콘 없음:', d['name'], missing)
        open(os.path.join(out, d['name'] + '.svg'), 'w').write(build(d, '{{ site.baseurl }}/assets/img/icons/') + '\n')
        if preview:
            os.makedirs(preview, exist_ok=True)
            open(os.path.join(preview, d['name'] + '.svg'), 'w').write(
                build(d, 'file://' + os.path.join(ROOT, 'assets/img/icons') + '/'))
        print('wrote', d['name'])
