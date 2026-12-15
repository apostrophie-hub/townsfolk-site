"""Ten logo directions for Townsfolk. All type is outlined, so no logo depends on a web font."""
import math, os, json
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from playwright.sync_api import sync_playwright

D = '/home/claude/logos/'; FD = D + 'fonts/'; OUT = D + 'out/'
PINE = '#0f3d36'; PINE2 = '#17544a'; LAWN = '#1f6a50'; LAWN2 = '#2f8058'; SKY = '#bfe3ea'; DAWN = '#ffefd3'
GOLD = '#ffd38a'; SUN = '#ff4a1c'; BRICK = '#a5310f'; CREAM = '#fff9ee'; NIGHT = '#1f3464'
SPEC = {'np': ('NationalPark', {'wght': 800}), 'ov': ('Overpass', {'wght': 800}), 'bit': ('Bitter', {'wght': 800}),
        'bit7': ('Bitter', {'wght': 700}), 'atk': ('AtkinsonNext', {'wght': 800}), 'atk5': ('AtkinsonNext', {'wght': 500}),
        'osw': ('Oswald', {'wght': 700}), 'osw5': ('Oswald', {'wght': 500}), 'nun': ('Nunito', {'wght': 900}),
        'fra': ('Fraunces', {'wght': 700, 'opsz': 144, 'SOFT': 60, 'WONK': 0}), 'ys': ('YoungSerif', {})}
F = {}


def font(k):
    if k not in F:
        name, ax = SPEC[k]; p = f'{FD}inst_{k}.ttf'
        if not os.path.exists(p):
            t = TTFont(FD + name + '.ttf')
            if ax: t = instancer.instantiateVariableFont(t, ax)
            t.save(p)
        t = TTFont(p); u = t['head'].unitsPerEm
        F[k] = dict(gs=t.getGlyphSet(), cm=t.getBestCmap(), upm=u, cap=t['OS/2'].sCapHeight / u, xh=t['OS/2'].sxHeight / u)
    return F[k]


class Meas:
    def __init__(s):
        for k in SPEC: font(k)
        s.pw = sync_playwright().start()
        s.b = s.pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--allow-file-access-from-files'])
        s.pg = s.b.new_page(); s.c = {}
        css = ''.join(f"@font-face{{font-family:'{k}';src:url('file://{FD}inst_{k}.ttf')}}" for k in SPEC)
        open(D + 'm.html', 'w').write(f'<style>{css}</style><body style="margin:0"><span id=t style="white-space:nowrap;font-size:1000px;font-variant-ligatures:none"></span><svg id=s width=10 height=10></svg>')
        s.pg.goto('file://' + D + 'm.html')

    def __call__(s, k, text, track=0):
        key = (k, text, track)
        if key not in s.c:
            s.c[key] = s.pg.evaluate('''async([k,text,track])=>{const e=document.getElementById('t');e.style.fontFamily="'"+k+"'";e.style.letterSpacing=track+'em';e.textContent=text;await document.fonts.load("1000px '"+k+"'");if(!document.fonts.check("1000px '"+k+"'"))throw new Error('font '+k);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const n=e.firstChild,o=[];for(let i=0;i<n.length;i++){const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+1);const b=r.getBoundingClientRect();o.push([b.left/1000,b.width/1000])}return o}''', [k, text, track])
        return s.c[key]

    def bbox(s, inner):
        return s.pg.evaluate('''(h)=>{const v=document.getElementById('s');v.innerHTML='<g id="all">'+h+'</g>';const b=document.getElementById('all').getBBox();return [b.x,b.y,b.width,b.height]}''', inner)


MEAS = None
nt = lambda v: ('%.1f' % v).rstrip('0').rstrip('.')
n1 = lambda v: ('%.1f' % v).rstrip('0').rstrip('.')


def gb(k, ch):
    f = font(k); bp = BoundsPen(f['gs']); f['gs'][f['cm'][ord(ch)]].draw(bp)
    return [v / f['upm'] for v in bp.bounds]


def gpath(k, ch, em, x, y):
    f = font(k); s = em / f['upm']; pen = SVGPathPen(f['gs'], ntos=nt)
    f['gs'][f['cm'][ord(ch)]].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
    return pen.getCommands()


def draw(k, text, em, x=0, y=0, fill=PINE, track=0, repl=None):
    """Outline text with real kerning. repl {index: (fn, size_em or None)} swaps a glyph for a round shape."""
    xs = MEAS(k, text, track); d = ''; extra = ''; shift = 0; boxes = []
    for i, (ch, (gx, gw)) in enumerate(zip(text, xs)):
        X = x + gx * em + shift
        if ch == ' ': continue
        b = gb(k, ch)
        if repl and i in repl:
            fn, size, *pad = repl[i]; wb = (b[2] - b[0]) * em; pad = pad[0] * em if pad else 0; X += pad; shift += pad
            if size: Dm = size * em; cy = y - Dm / 2 + 0.012 * em
            else: Dm = (b[3] - b[1]) * em; cy = y - (b[1] + b[3]) / 2 * em
            cx = X + b[0] * em + Dm / 2
            extra += fn(cx, cy, Dm); shift += Dm - wb
            boxes.append((cx - Dm / 2, cy - Dm / 2, cx + Dm / 2, cy + Dm / 2))
        else:
            d += gpath(k, ch, em, X, y); boxes.append((X + b[0] * em, y - b[3] * em, X + b[2] * em, y - b[1] * em))
    W = (xs[-1][0] + xs[-1][1] - track) * em + shift
    ink = (min(v[0] for v in boxes), min(v[1] for v in boxes), max(v[2] for v in boxes), max(v[3] for v in boxes))
    return f'<path fill="{fill}" d="{d}"/>' + extra, W, ink


def arc(k, text, em, R, fill, track=0, bottom=False):
    xs = MEAS(k, text, track); W = xs[-1][0] + xs[-1][1] - track; out = ''
    for ch, (gx, gw) in zip(text, xs):
        if ch == ' ': continue
        adv = gw - track; a = math.degrees((gx + adv / 2 - W / 2) * em / R); d = gpath(k, ch, em, -adv / 2 * em, 0)
        out += f'<path transform="rotate({-a if bottom else a:.2f}) translate(0 {R if bottom else -R})" d="{d}"/>'
    return f'<g fill="{fill}">{out}</g>', math.degrees(W * em / R)


def person(x, base, w, hh, r, c):
    return f'<path fill="{c}" d="M{n1(x - w / 2)} {base}V{n1(base - hh + w / 2)}a{w / 2} {w / 2} 0 0 1 {w} 0V{base}z"/><circle cx="{x}" cy="{n1(base - hh - r - 2.2)}" r="{r}" fill="{c}"/>'


def A(dark):  # Street sign
    g, W, ink = draw('ov', 'Townsfolk', 100, 0, 0, CREAM)
    px, py = 50, 32; x0 = ink[0] - px; y0 = ink[1] - py; bw = ink[2] - ink[0] + 2 * px; bh = ink[3] - ink[1] + 2 * py; cx = x0 + bw / 2
    blade = LAWN2 if dark else LAWN; post = '#c6d8d3' if dark else '#7f958f'
    return (f'<rect x="{n1(cx - 11)}" y="{n1(y0 + bh - 4)}" width="22" height="92" fill="{post}"/><rect x="{n1(cx - 36)}" y="{n1(y0 + bh - 4)}" width="72" height="20" rx="4" fill="{post}"/>'
            f'<rect x="{n1(x0)}" y="{n1(y0)}" width="{n1(bw)}" height="{n1(bh)}" rx="18" fill="{blade}"/>'
            f'<rect x="{n1(x0 + 9)}" y="{n1(y0 + 9)}" width="{n1(bw - 18)}" height="{n1(bh - 18)}" rx="10" fill="none" stroke="{CREAM}" stroke-width="4"/>' + g)


def B(dark):  # Town seal
    ring = CREAM if dark else PINE; txt = PINE if dark else CREAM; dot = SUN if dark else GOLD
    t1, a1 = arc('bit', 'TOWNSFOLK', 37, 113, txt, 0.1)
    t2, a2 = arc('bit7', 'WEBSITES THE WHOLE TOWN CAN USE', 15.5, 137, txt, 0.13, bottom=True)
    mid = math.radians((a1 / 2 + (180 - a2 / 2)) / 2); dx = 126 * math.sin(mid); dy = -126 * math.cos(mid)
    fig = person(18.5, 50, 13, 19, 5.6, CREAM) + person(33.5, 50, 9, 11, 4.2, SUN) + person(46.5, 50, 11.5, 15.5, 5, GOLD)
    return (f'<circle r="160" fill="{ring}"/><circle r="152" fill="none" stroke="{txt}" stroke-width="2"/>'
            f'<circle r="98" fill="{PINE2}" stroke="{txt}" stroke-width="3"/>'
            f'<path fill="{LAWN2}" d="M-84.3 46Q0 34 84.3 46A96 96 0 0 1 -84.3 46z"/>'
            f'<g transform="translate(-104 -104.2) scale(3.2)">{fig}</g>'
            f'{t1}{t2}<circle cx="{n1(dx)}" cy="{n1(dy)}" r="4.5" fill="{dot}"/><circle cx="{n1(-dx)}" cy="{n1(dy)}" r="4.5" fill="{dot}"/>')


def C(dark):  # Town clock
    ink_c = CREAM if dark else PINE; face = PINE2 if dark else CREAM; dot = GOLD if dark else SUN

    def clock(cx, cy, Dm):
        r = Dm / 2; fr = r - 11.5
        h = lambda ang, L: (n1(cx + L * math.sin(math.radians(ang))), n1(cy - L * math.cos(math.radians(ang))))
        m = h(60, fr * 0.78); hr = h(-55, fr * 0.56)
        return (f'<circle cx="{n1(cx)}" cy="{n1(cy)}" r="{n1(r)}" fill="{ink_c}"/><circle cx="{n1(cx)}" cy="{n1(cy)}" r="{n1(fr)}" fill="{face}"/>'
                f'<path d="M{n1(cx)} {n1(cy)}L{m[0]} {m[1]}M{n1(cx)} {n1(cy)}L{hr[0]} {hr[1]}" stroke="{ink_c}" stroke-width="6.5" stroke-linecap="round" fill="none"/>'
                f'<circle cx="{n1(cx)}" cy="{n1(cy)}" r="4.2" fill="{dot}"/>')
    g, W, ink = draw('bit', 'Townsfolk', 100, 0, 0, ink_c, -0.005, repl={1: (clock, 0.74, 0.1)})
    return g


def Dd(dark):  # Front door
    wm = CREAM if dark else PINE; arch = LAWN2 if dark else PINE
    w, h, i = 104, 134, 15; r = w / 2; ri = r - i; top = -h
    g, W, ink = draw('atk', 'Townsfolk', 100, w + 44, 0, wm, -0.01)
    return (f'<rect x="-9" y="0" width="{w + 18}" height="9" rx="2" fill="{arch}"/><path fill="{arch}" d="M0 0V{top + r}a{r} {r} 0 0 1 {w} 0V0z"/>'
            f'<path fill="{GOLD}" d="M{i} 0V{top + r}a{ri} {ri} 0 0 1 {w - 2 * i} 0V0z"/>'
            f'<path fill="{SUN}" d="M{i} 0V{top + r + 3}L{i + 37} {top + r + 30}V-11z"/><circle cx="{i + 29}" cy="-50" r="3.6" fill="{CREAM}"/>' + g)


def E(dark):  # Bunting
    wm = CREAM if dark else PINE; cols = [SUN, GOLD, CREAM, SKY] if dark else [SUN, GOLD, LAWN, SKY]
    g, W, ink = draw('np', 'Townsfolk', 100, 0, 0, wm, -0.012)
    x0, x1 = ink[0] - 4, ink[2] + 4; ys = ink[1] - 74; sag = 20
    py = lambda t: (1 - t) ** 2 * ys + 2 * (1 - t) * t * (ys + 2 * sag) + t * t * ys
    px = lambda t: x0 + (x1 - x0) * t; fl = ''
    for j in range(9):
        t0, t1 = (j + 0.13) / 9, (j + 0.87) / 9
        fl += f'<path fill="{cols[j % 4]}" d="M{n1(px(t0))} {n1(py(t0))}L{n1(px(t1))} {n1(py(t1))}L{n1((px(t0) + px(t1)) / 2)} {n1((py(t0) + py(t1)) / 2 + 36)}z"/>'
    return fl + f'<path d="M{n1(x0)} {n1(ys)}Q{n1((x0 + x1) / 2)} {n1(ys + 2 * sag)} {n1(x1)} {n1(ys)}" stroke="{wm}" stroke-width="3.2" stroke-linecap="round" fill="none"/>' + g


def Fs(dark):  # Clerk's stamp
    c = GOLD if dark else BRICK
    g, W, ink = draw('osw', 'TOWNSFOLK', 96, 0, 0, c, 0.05)
    xs = MEAS('osw5', 'OPEN TO ALL RESIDENTS', 0.17); W2 = (xs[-1][0] + xs[-1][1] - 0.17) * 25
    g2, _, ink2 = draw('osw5', 'OPEN TO ALL RESIDENTS', 25, (W - W2) / 2, 46, c, 0.17)
    x0 = ink[0] - 40; y0 = ink[1] - 30; bw = ink[2] - ink[0] + 80; bh = (46 - ink[1]) + 30 + 28

    def star(cx, cy, R):
        pts = []
        for q in range(10):
            a = math.radians(-90 + q * 36); rr = R if q % 2 == 0 else R * 0.42; pts.append(f'{n1(cx + rr * math.cos(a))} {n1(cy + rr * math.sin(a))}')
        return f'<path fill="{c}" d="M{"L".join(pts)}z"/>'
    return (f'<g transform="rotate(-4)"><rect x="{n1(x0)}" y="{n1(y0)}" width="{n1(bw)}" height="{n1(bh)}" rx="12" fill="none" stroke="{c}" stroke-width="7"/>'
            f'<rect x="{n1(x0 + 13)}" y="{n1(y0 + 13)}" width="{n1(bw - 26)}" height="{n1(bh - 26)}" rx="5" fill="none" stroke="{c}" stroke-width="2.4"/>'
            f'{g}{g2}{star(ink2[0] - 22, 37, 8)}{star(ink2[2] + 22, 37, 8)}</g>')


def G(dark):  # Neighbors in the name
    wm = CREAM if dark else PINE; c2 = GOLD if dark else LAWN

    def who(c):
        def fn(cx, cy, Dm):
            r = Dm / 2; bw = Dm * 1.16; top = cy + r + 8; bh = bw / 2 + 5
            return f'<circle cx="{n1(cx)}" cy="{n1(cy)}" r="{n1(r)}" fill="{c}"/><path fill="{c}" d="M{n1(cx - bw / 2)} {n1(top + bh)}V{n1(top + bw / 2)}a{n1(bw / 2)} {n1(bw / 2)} 0 0 1 {n1(bw)} 0V{n1(top + bh)}z"/>'
        return fn
    g, W, ink = draw('nun', 'townsfolk', 100, 0, 0, wm, 0, repl={1: (who(SUN), None), 6: (who(c2), None)})
    return g


def H(dark):  # Town square, nine blocks
    T, gap = 92, 8; wm = CREAM if dark else PINE; dk = CREAM if dark else PINE; dkt = PINE if dark else CREAM
    tiles = [('T', dk, dkt), ('O', DAWN, SUN), ('W', LAWN2 if dark else LAWN, CREAM), ('N', SKY, PINE), ('S', GOLD, PINE), ('F', dk, dkt),
             ('O', SUN, CREAM), ('L', LAWN2 if dark else LAWN, CREAM), ('K', SKY, PINE)]
    out = ''
    for j, (ch, bg, fg) in enumerate(tiles):
        x = (j % 3) * (T + gap); y = (j // 3) * (T + gap); b = gb('np', ch); em = 60
        gx = x + T / 2 - (b[0] + b[2]) / 2 * em; gy = y + T / 2 + (b[1] + b[3]) / 2 * em
        out += f'<rect x="{x}" y="{y}" width="{T}" height="{T}" rx="14" fill="{bg}"/><path fill="{fg}" d="{gpath("np", ch, em, gx, gy)}"/>'
    Hh = 3 * T + 2 * gap; em = 88
    g, W, ink = draw('np', 'Townsfolk', em, Hh + 46, Hh / 2 + 0.35 * em, wm, -0.012)
    return out + g


def I(dark):  # Day and night
    wm = CREAM if dark else PINE; night = '#3f5fae' if dark else NIGHT

    def sun(cx, cy, Dm): return f'<circle cx="{n1(cx)}" cy="{n1(cy)}" r="{n1(Dm / 2)}" fill="{SUN}"/>'

    def moon(cx, cy, Dm):
        r = Dm / 2; a = 0.6 * r; mx = cx - 0.06 * r
        return (f'<circle cx="{n1(cx)}" cy="{n1(cy)}" r="{n1(r)}" fill="{night}"/><circle cx="{n1(mx)}" cy="{n1(cy)}" r="{n1(a)}" fill="{CREAM}"/>'
                f'<circle cx="{n1(mx + 0.44 * a)}" cy="{n1(cy - 0.14 * a)}" r="{n1(0.82 * a)}" fill="{night}"/>')
    g, W, ink = draw('fra', 'Townsfolk', 100, 0, 0, wm, -0.01, repl={1: (sun, None, 0.012), 6: (moon, None, 0.03)})
    return g


def J(dark):  # Stacked serif, type only
    wm = CREAM if dark else PINE; sub = '#d9ebe5' if dark else '#3f5a54'; em = 120; lead = 108
    g1, W1, i1 = draw('ys', 'Towns', em, 0, 0, wm, -0.015); g2, W2, i2 = draw('ys', 'folk', em, 0, lead, wm, -0.015)
    g3, W3, i3 = draw('atk5', 'Websites the whole town can use', 21.5, i1[0], lead + 64, sub, 0.005)
    return g1 + g2 + f'<rect x="{n1(i1[0])}" y="{lead + 22}" width="64" height="6" rx="3" fill="{GOLD if dark else SUN}"/>' + g3


LOGOS = [('A', 'Street sign', A), ('B', 'Town seal', B), ('C', 'Town clock', C), ('D', 'Front door', Dd), ('E', 'Bunting', E),
         ('F', 'Clerk stamp', Fs), ('G', 'Neighbors in the name', G), ('H', 'Town square', H), ('I', 'Day and night', I), ('J', 'Stacked serif', J)]

if __name__ == '__main__':
    MEAS = Meas(); info = {}
    for key, name, fn in LOGOS:
        for dark in (False, True):
            inner = fn(dark); x, y, w, h = MEAS.bbox(inner); p = 10
            vb = f'{n1(x - p)} {n1(y - p)} {n1(w + 2 * p)} {n1(h + 2 * p)}'
            fnm = f'{key}{"-dark" if dark else ""}.svg'
            open(OUT + fnm, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{inner}</svg>')
            info[fnm] = [round(w + 2 * p, 1), round(h + 2 * p, 1), os.path.getsize(OUT + fnm)]
    json.dump(info, open(OUT + 'info.json', 'w')); print(info)
    rows = ''
    for key, name, fn in LOGOS:
        rows += (f'<div class="c"><b>{key}. {name}</b><div class="l"><img src="{key}.svg"></div>'
                 f'<div class="r"><div class="d"><img src="{key}-dark.svg"></div><div class="s"><img src="{key}.svg" style="max-width:130px;max-height:60px"><img src="{key}.svg" style="max-width:64px;max-height:30px"></div></div></div>')
    open(OUT + 'sheet.html', 'w').write('<style>body{margin:0;padding:16px;background:#8a9a96;font:14px sans-serif;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}.c{background:#fff}.c b{display:block;padding:6px 10px}.l{background:#fffdf8;height:210px;display:flex;align-items:center;justify-content:center}.l img{max-width:330px;max-height:160px}.r{display:grid;grid-template-columns:1fr 1fr}.d{background:#0f3d36;height:110px;display:flex;align-items:center;justify-content:center}.d img{max-width:150px;max-height:80px}.s{display:flex;gap:10px;align-items:center;justify-content:center}</style>' + rows)
    pg = MEAS.b.new_page(viewport={'width': 1680, 'height': 1140}); pg.goto('file://' + OUT + 'sheet.html'); pg.wait_for_timeout(500)
    pg.screenshot(path=OUT + 'sheet.png'); MEAS.b.close(); MEAS.pw.stop()
