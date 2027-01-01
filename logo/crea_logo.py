"""Crea logo e icone (SVG e PNG). Servono fonttools, brotli, playwright e Chrome.
Uso: python3 crea_logo.py [percorso di chrome]"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
Q = Path(__file__).resolve().parent; R = Q.parent
NAVY, GOLD = "#14265C", "#FFC21F"

def testo(file, t, alto, x, y, colore, centro=False, spazio=0):
    """scritta trasformata in tracciati: alto = corpo in px, y = linea di base"""
    f = TTFont(R / "app/fonts" / f"{file}-normal.woff2"); g = f.getGlyphSet(); m = f.getBestCmap(); k = alto / f["head"].unitsPerEm
    w = sum(g[m[ord(c)]].width for c in t) * k + spazio * (len(t) - 1)
    px = x - w / 2 if centro else x; o = ""
    for c in t:
        p = SVGPathPen(g, lambda v: f"{v:.0f}"); g[m[ord(c)]].draw(p)
        o += f'<path transform="translate({px:.2f} {y}) scale({k:.5f} {-k:.5f})" d="{p.getCommands()}"/>'
        px += g[m[ord(c)]].width * k + spazio
    return f'<g fill="{colore}">{o}</g>', w

def stella(cx, cy, r, colore):
    import math
    p = " ".join(f"{cx + (r if i % 2 == 0 else r * .46) * math.sin(i * math.pi / 5):.1f},{cy - (r if i % 2 == 0 else r * .46) * math.cos(i * math.pi / 5):.1f}" for i in range(10))
    return f'<polygon points="{p}" fill="{colore}"/>'

def emblema():
    """sacchetto rosso da cui esce il 90; spazio 400x400"""
    n, _ = testo("alfa-slab-one-latin-400", "90", 92, 200, 161, "#B3122B", True)
    return f'''<path d="M104 196Q200 156 296 196Q300 226 200 230Q100 226 104 196Z" fill="#5A0A18"/>
<g transform="rotate(-8 200 128)"><circle cx="200" cy="128" r="92" fill="#C98F4E"/><circle cx="200" cy="128" r="84" fill="#F7E0BA"/><circle cx="200" cy="128" r="77" fill="#D9A566"/><circle cx="200" cy="128" r="73" fill="#F0CF9C"/>{n}</g>
<path d="M104 196Q102 222 200 228Q298 222 296 196Q306 232 286 254Q352 306 344 346Q334 392 200 392Q66 392 56 346Q48 306 114 254Q94 232 104 196Z" fill="#D3223B"/>
<path d="M104 196Q102 222 200 228Q298 222 296 196Q306 232 286 254Q200 276 114 254Q94 232 104 196Z" fill="#EE4F63"/>
<path d="M150 224Q147 240 152 258M200 229V264M250 224Q253 240 248 258" stroke="#B3122B" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M112 257Q200 282 288 257" stroke="{GOLD}" stroke-width="13" fill="none" stroke-linecap="round"/>
<path d="M280 260Q308 274 304 306" stroke="{GOLD}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="303" cy="312" r="11" fill="{GOLD}"/>
{stella(196, 334, 38, GOLD)}'''

def mono():
    """versione a un colore, per le icone a tema di Android 13"""
    n, _ = testo("alfa-slab-one-latin-400", "90", 92, 200, 161, "#000", True)
    return f'''<mask id="m"><rect width="400" height="400" fill="#fff"/><g transform="rotate(-8 200 128)">{n}</g><path d="M112 257Q200 282 288 257" stroke="#000" stroke-width="13" fill="none"/>{stella(196, 334, 38, "#000")}<path d="M96 196Q102 226 200 232Q298 226 304 196" stroke="#000" stroke-width="10" fill="none"/></mask>
<g mask="url(#m)"><g transform="rotate(-8 200 128)"><circle cx="200" cy="128" r="92"/></g><path d="M104 196Q102 222 200 228Q298 222 296 196Q306 232 286 254Q352 306 344 346Q334 392 200 392Q66 392 56 346Q48 306 114 254Q94 232 104 196Z"/></g>'''

NEVE = '<g fill="#fff" opacity=".9">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(70, 120, 7), (110, 300, 5), (440, 150, 7), (400, 70, 5), (150, 60, 5), (452, 330, 6), (52, 210, 4), (330, 44, 4)]) + "</g>"
svg = lambda w, h, c, vb=None: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}">{c}</svg>\n'
def icona(rx): return svg(512, 512, f'<rect width="512" height="512" rx="{rx}" fill="{NAVY}"/>{NEVE}<g transform="translate(28 20) scale(1.14)">{emblema()}</g>')
# icona adattiva: 108 unita', il disegno resta nel cerchio sicuro di 66
def strato(c): return svg(432, 432, f'<g transform="translate(24 23.6) scale(.15)">{c}</g>', "0 0 108 108")

def marchio(my, tom):
    a, w1 = testo("berkshire-swash-latin-400", "my", 150, 430, 262, my); b, w2 = testo("berkshire-swash-latin-400", "Tombola", 190, 430 + w1 + 8, 262, tom)
    W = round(430 + w1 + 8 + w2 + 30)
    return svg(W, 400, emblema() + a + b), W

F = {"icona.svg": (icona(112), 512, 512), "emblema.svg": (svg(400, 400, emblema()), 400, 400)}
l, W = marchio("#B3122B", NAVY); F["logo.svg"] = (l, W, 400)
l, W = marchio(GOLD, "#fff"); F["logo-scuro.svg"] = (l, W, 400)
for n, (s, _, _) in F.items(): (Q / n).write_text(s, "utf-8")

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=sys.argv[1] if len(sys.argv) > 1 else None, args=["--no-sandbox"]); g = b.new_page()
    def png(s, w, h, dove):
        dove.parent.mkdir(parents=True, exist_ok=True); g.set_viewport_size(dict(width=w, height=h))
        g.set_content(f'<style>body{{margin:0}}svg{{display:block;width:{w}px;height:{h}px}}</style>{s}'); g.screenshot(path=str(dove), omit_background=True)
    png(F["icona.svg"][0], 512, 512, Q / "icona-512.png")
    for n in ("logo", "logo-scuro"): png(F[n + ".svg"][0], F[n + ".svg"][1], 400, Q / f"{n}.png")
    for d, k in dict(mdpi=1, hdpi=1.5, xhdpi=2, xxhdpi=3, xxxhdpi=4).items():
        m = R / f"android/res/mipmap-{d}"
        png(icona(112), int(48 * k), int(48 * k), m / "icon.png")
        png(strato(emblema()), int(108 * k), int(108 * k), m / "icon_fg.png"); png(strato(mono()), int(108 * k), int(108 * k), m / "icon_mono.png")
    # anteprima delle forme del telefono
    forma = lambda r, c, bg: f'<div style="width:220px;height:220px;border-radius:{r};overflow:hidden;background:{bg}"><div style="margin:-55px;width:330px">{c.replace("<svg ", "<svg style=width:330px;height:330px ", 1)}</div></div>'
    g.set_viewport_size(dict(width=1500, height=800))
    g.set_content(f'<body style="margin:20px;font:16px sans-serif;background:#e9edf3"><div style="display:flex;gap:24px;align-items:center">{forma("50%", strato(emblema()), NAVY)}{forma("28%", strato(emblema()), NAVY)}{forma("50%", strato(mono()), "#C9D8F7")}<img width=220 src="data:image/svg+xml;base64,{__import__("base64").b64encode(F["icona.svg"][0].encode()).decode()}"><img width=48 src="data:image/svg+xml;base64,{__import__("base64").b64encode(F["icona.svg"][0].encode()).decode()}"></div><div style="background:#fff;margin-top:20px;padding:20px"><div style="zoom:.5">{F["logo.svg"][0]}</div></div><div style="background:#0C1840;padding:20px"><div style="zoom:.5">{F["logo-scuro.svg"][0]}</div></div>')
    g.screenshot(path="/tmp/logo.png"); b.close()
