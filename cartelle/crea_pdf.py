"""Crea Tombola-da-stampare.pdf dai fogli in design/. Servono playwright e Chrome/Chromium.
Uso: python3 crea_pdf.py [percorso di chrome]"""
import json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
Q = Path(__file__).resolve().parent
idx = json.loads((Q / "design/canvas.json").read_text("utf-8"))
F = (Q / "../app/fonts").resolve().as_uri()
css = "".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url({F}/{f}-normal.woff2)}}" for n, f, w in [
    ("Alfa Slab One", "alfa-slab-one-latin-400", 400), ("Berkshire Swash", "berkshire-swash-latin-400", 400),
    ("Barlow Semi Condensed", "barlow-semi-condensed-latin-600", 600), ("Barlow Semi Condensed", "barlow-semi-condensed-latin-700", 700)])
body = ""
for i, nome in enumerate(idx["order"]):
    s = (Q / "design" / nome).read_text("utf-8")
    m = re.search(r"</helmet>(.*?)</x-dc>", s, re.S).group(1)
    if "<sc-for" in m:  # tabellone: sviluppa le 90 caselle
        nomi = json.loads(re.search(r"const names = (\[.*?\]);", s, re.S).group(1))
        col = json.loads(re.search(r"const colors = (\[.*?\]);", s).group(1))
        testa, est = m.split("<sc-for", 1)
        est = est.split(">", 1)[1]
        apre, resto = est.split("<sc-for", 1)
        cella, resto = resto.split(">", 1)[1].split("</sc-for>", 1)
        chiude, coda = resto.split("</sc-for>", 1)
        out = ""
        for b, c in enumerate(col):
            st = b // 2 * 30 + b % 2 * 5
            celle = "".join(cella.replace("{{ c.n }}", str(n)).replace("{{ c.t }}", nomi[n - 1])
                            for r in range(3) for n in range(st + r * 10 + 1, st + r * 10 + 6))
            out += (apre + celle + chiude).replace("{{ b.color }}", c)
        m = testa + out + coda
    assert "{{" not in m, nome
    k = idx["boards"][nome]
    css += f"@page p{i}{{size:{'297mm 210mm' if k['w'] > k['h'] else '210mm 297mm'};margin:0}}"
    body += f'<section style="page:p{i};width:{k["w"]}px;height:{k["h"] - 1}px;overflow:hidden;break-after:{"auto" if i == len(idx["order"]) - 1 else "page"}">{m}</section>'
tmp = Q / "_stampa.html"
tmp.write_text(f'<!doctype html><html lang="it"><meta charset="utf-8"><style>{css}body{{margin:0;-webkit-print-color-adjust:exact}}</style>{body}</html>', "utf-8")
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=sys.argv[1] if len(sys.argv) > 1 else None, args=["--no-sandbox"])
        g = b.new_page(); g.goto(tmp.as_uri()); g.evaluate("document.fonts.ready")
        g.pdf(path=str(Q / "Tombola-da-stampare.pdf"), prefer_css_page_size=True, print_background=True); b.close()
finally:
    tmp.unlink()
