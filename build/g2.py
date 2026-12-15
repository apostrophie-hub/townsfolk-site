"""Option G refined: the two o letters stay hollow (the real letter o), in two colors, each with a body below."""
import logos as L, json, os
from logos import PINE, LAWN, LAWN2, GOLD, SUN, CREAM, n1
L.MEAS = L.Meas()

def mark(ink, c1, c2, em=100):
    xs = L.MEAS('nun', 'townsfolk', 0); d = ''; out = ''
    for i, (ch, (gx, gw)) in enumerate(zip('townsfolk', xs)):
        p = L.gpath('nun', ch, em, gx * em, 0)
        if ch != 'o': d += p; continue
        c = c1 if i == 1 else c2; b = L.gb('nun', 'o'); Dm = (b[3] - b[1]) * em
        cx = (gx + (b[0] + b[2]) / 2) * em; bw = Dm * 1.16; top = -b[1] * em + 8; bh = bw / 2 + 5
        out += f'<path fill="{c}" d="{p}"/><path fill="{c}" d="M{n1(cx - bw / 2)} {n1(top + bh)}V{n1(top + bw / 2)}a{n1(bw / 2)} {n1(bw / 2)} 0 0 1 {n1(bw)} 0V{n1(top + bh)}z"/>'
    return f'<path fill="{ink}" d="{d}"/>' + out

def icon(tile, c1, c2):
    def fig(cx, c): return f'<circle cx="{cx}" cy="24" r="6.6" fill="none" stroke="{c}" stroke-width="5"/><path fill="{c}" d="M{cx - 10.5} 49V46.5a10.5 10.5 0 0 1 21 0V49z"/>'
    return f'<rect width="64" height="64" rx="14" fill="{tile}"/>' + fig(20.5, c1) + fig(43.5, c2)

V = {'G2': mark(PINE, SUN, LAWN2), 'G2-dark': mark(CREAM, SUN, GOLD), 'G2-black': mark('#111111', '#111111', '#111111'), 'G2-lawn': mark(PINE, SUN, LAWN)}
info = {}
for k, inner in V.items():
    x, y, w, h = L.MEAS.bbox(inner); p = 10
    open(L.OUT + k + '.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{n1(x - p)} {n1(y - p)} {n1(w + 2 * p)} {n1(h + 2 * p)}">{inner}</svg>'); info[k] = [round(w + 2 * p, 1), round(h + 2 * p, 1)]
open(L.OUT + 'G2-icon.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{icon(PINE, SUN, GOLD)}</svg>')
json.dump(info, open(L.OUT + 'g2info.json', 'w')); print(info)
open(L.OUT + 'g2.html', 'w').write('<body style="margin:0;background:#fffdf8;display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:24px;align-items:center"><img src="G2.svg" style="width:640px"><img src="G2-lawn.svg" style="width:640px"><div style="background:#0f3d36;padding:30px"><img src="G2-dark.svg" style="width:560px"></div><div style="background:#fff;padding:30px;display:flex;gap:30px;align-items:center"><img src="G2-black.svg" style="width:300px"><img src="G2-icon.svg" style="width:96px"><img src="G2-icon.svg" style="width:32px"><img src="G2.svg" style="width:150px"><img src="G2.svg" style="width:72px"></div></body>')
pg = L.MEAS.b.new_page(viewport={'width': 1400, 'height': 520}); pg.goto('file://' + L.OUT + 'g2.html'); pg.wait_for_timeout(400); pg.screenshot(path=L.OUT + 'g2.png'); L.MEAS.b.close(); L.MEAS.pw.stop()
