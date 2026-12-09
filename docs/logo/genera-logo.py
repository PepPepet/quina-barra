# Genera el logo de Quina Barra! (25/11/2026).
# Les barres surten d'unes tirades a l'atzar fixes (llavors 11, 1714, 917, 2026):
# tornar-lo a executar dona exactament el mateix dibuix.
# Cal Inkscape (text a traços i PNG) i Pillow (icona .ico).
import math, os, subprocess, sys
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
INKSCAPE = "inkscape"
VERMELL = "#da121a"
FOSC = "#1f1f1f"

def rng(s):
    st = [s]
    def f():
        st[0] = (st[0] * 16807) % 2147483647
        return (st[0] - 1) / 2147483646
    return f

def barra(cx, top, L, w, rot, seed, drops, side):
    r = rng(seed); p = []; d = 0.0
    n = 6
    for k in range(n + 1):
        a = r()
        p.append((-w / 2 + w * k / n, (a - 0.5) * 6 - (r() * 4 if r() < 0.25 else 0)))
    y = 5
    while y < L * 0.78:
        d = d * 0.6 + (r() - 0.5) * 1.6
        if r() < 0.07:
            s = -1 if r() < 0.5 else 1
            d += s * (0.6 + r() * 1.1)
        p.append((w / 2 + d, y)); y += 5
    while y < L:
        d = d * 0.4 + (r() - 0.5) * 6
        p.append((w / 2 + d - (y - L * 0.78) * 0.2 * r(), y)); y += 4
    n = 7
    for k in range(1, n):
        x = w / 2 - w * k / n + (r() - 0.5) * 2
        yy = L + (-r() * 12 if k % 2 else r() * 16)
        p.append((x, yy))
    d = 0.0; y = L
    while y > L * 0.78:
        d = d * 0.4 + (r() - 0.5) * 6
        p.append((-w / 2 + d + (y - L * 0.78) * 0.2 * r(), y)); y -= 4
    while y > 5:
        d = d * 0.6 + (r() - 0.5) * 1.6
        if r() < 0.07:
            s = -1 if r() < 0.5 else 1
            d += s * (0.6 + r() * 1.1)
        p.append((-w / 2 + d, y)); y -= 5
    cercles = []
    q = rng(seed * 7 + 3)
    for k in range(drops):
        bx = (q() - 0.5) * w * 1.1; by = L + 8 + q() * 16; rr = 1.2 + q() * 2
        cercles.append((bx, by, rr))
    if side:
        cercles.append((w / 2 + 5, L * 0.3, 1.4))
    return cx, top, rot, p, cercles

BARRES = [barra(-69, -96, 188, 23, -1.5, 11, 1, False),
          barra(-23, -104, 200, 24, 1, 1714, 2, False),
          barra(23, -99, 192, 22, -0.5, 917, 0, True),
          barra(69, -92, 180, 23, 2, 2026, 1, False)]

def svg_barres():
    out = []
    for cx, top, rot, p, cercles in BARRES:
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in p) + "Z"
        c = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}"/>' for x, y, rr in cercles)
        out.append(f'<g transform="translate({cx} {top}) rotate({rot})"><path d="{d}"/>{c}</g>')
    return f'<g fill="{VERMELL}">' + "".join(out) + "</g>"

def limits_barres():
    xs, ys = [], []
    for cx, top, rot, p, cercles in BARRES:
        a = math.radians(rot)
        pts = list(p) + [(x + dx, y + dy) for x, y, rr in cercles for dx, dy in ((rr, rr), (-rr, -rr))]
        for x, y in pts:
            xs.append(cx + x * math.cos(a) - y * math.sin(a))
            ys.append(top + x * math.sin(a) + y * math.cos(a))
    return min(xs), min(ys), max(xs), max(ys)

def escriu(nom, text):
    with open(os.path.join(AQUI, nom), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

def ink(*args):
    subprocess.run([INKSCAPE, *args], check=True, capture_output=True)

# 1. Logo horitzontal (barres centrades a 340,165 com a l'esbós)
x0, y0, x1, y1 = limits_barres()
mx = 6
vb = (70 - mx, math.floor(165 + y0) - mx, 540 + 2 * mx, math.ceil(y1 - y0) + 2 * mx)
horitzontal = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="{vb[2]*2}" height="{vb[3]*2}">
<title>Quina Barra!</title>
<rect x="70" y="140" width="540" height="50" rx="6" fill="{FOSC}"/>
<circle cx="98" cy="165" r="8" fill="#f5b400"/>
<text x="114" y="171" font-family="Noto Sans" font-size="16" fill="#e6e6e6">11°</text>
<text x="594" y="171" text-anchor="end" font-family="Noto Sans" font-size="16" fill="#e6e6e6">17:14</text>
<g transform="translate(340 165)">{svg_barres()}</g>
<text x="343" y="175" text-anchor="middle" font-family="Noto Sans" font-weight="bold" font-size="27" letter-spacing="6" fill="#ffffff">QUINA BARRA</text>
</svg>
'''
escriu("_logo-horitzontal-amb-font.svg", horitzontal)
ink(os.path.join(AQUI, "_logo-horitzontal-amb-font.svg"), "--export-text-to-path", "--export-plain-svg",
    "--export-filename=" + os.path.join(AQUI, "logo-horitzontal.svg"))
os.remove(os.path.join(AQUI, "_logo-horitzontal-amb-font.svg"))

# 2. Quadrat negre (icona gran, avatar, favicon)
quadrat = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="512" height="512">
<title>Quina Barra!</title>
<defs><clipPath id="c"><rect width="100" height="100" rx="18"/></clipPath></defs>
<rect width="100" height="100" rx="18" fill="{FOSC}"/>
<g clip-path="url(#c)"><g transform="translate(50 47) scale(0.4)">{svg_barres()}</g></g>
</svg>
'''
escriu("logo-quadrat.svg", quadrat)

# 3. Icones petites (16, 20 i 24 px): quatre ratlles netes, cada mida dibuixada píxel a píxel
#    mida: (x inicial, gruix, separació, [(y, alçada) de cada ratlla], radi de la cantonada)
PETITES = {16: (3, 2, 1, [(3, 10), (2, 11), (3, 10), (2, 11)], 3),
           20: (3, 2, 2, [(4, 12), (3, 14), (4, 13), (3, 13)], 4),
           24: (3, 3, 2, [(4, 15), (3, 17), (4, 16), (4, 15)], 4)}
for m, (x, g, sep, ratlles, rx) in PETITES.items():
    rects = "".join(f'<rect x="{x + i * (g + sep)}" y="{y}" width="{g}" height="{h}"/>'
                    for i, (y, h) in enumerate(ratlles))
    escriu(f"icona-{m}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {m} {m}" width="{m}" height="{m}" shape-rendering="crispEdges">
<rect width="{m}" height="{m}" rx="{rx}" fill="{FOSC}"/>
<g fill="{VERMELL}">{rects}</g>
</svg>
''')

# 4. PNG
png = os.path.join(AQUI, "png"); os.makedirs(png, exist_ok=True)
ink(os.path.join(AQUI, "logo-horitzontal.svg"), "--export-type=png", "-w", "1600",
    "--export-filename=" + os.path.join(png, "logo-horitzontal-1600.png"))
mides_grans = [32, 40, 48, 64, 128, 256, 512]
mides_petites = [16, 20, 24]
for m in mides_grans:
    ink(os.path.join(AQUI, "logo-quadrat.svg"), "--export-type=png", "-w", str(m), "-h", str(m),
        "--export-filename=" + os.path.join(png, f"logo-quadrat-{m}.png"))
for m in mides_petites:
    ink(os.path.join(AQUI, f"icona-{m}.svg"), "--export-type=png", "-w", str(m), "-h", str(m),
        "--export-filename=" + os.path.join(png, f"logo-quadrat-{m}.png"))

# 5. Icona .ico amb cada mida dibuixada a part
imatges = [Image.open(os.path.join(png, f"logo-quadrat-{m}.png")).convert("RGBA")
           for m in [256, 128, 64, 48, 40, 32, 24, 20, 16]]
imatges[0].save(os.path.join(AQUI, "QuinaBarra.ico"), format="ICO",
                sizes=[im.size for im in imatges], append_images=imatges[1:])
print("Fet")
