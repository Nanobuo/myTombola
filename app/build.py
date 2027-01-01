"""Inserisce caratteri, icona e logo in src.html e crea index.html. Uso: python3 build.py"""
import base64
from pathlib import Path
Q = Path(__file__).parent
FONT = [("Alfa Slab One", "alfa-slab-one-latin-400", 400), ("Berkshire Swash", "berkshire-swash-latin-400", 400),
        ("Barlow Semi Condensed", "barlow-semi-condensed-latin-600", 600)]
css = ""
for nome, file, peso in FONT:
    b = base64.b64encode((Q / "fonts" / f"{file}-normal.woff2").read_bytes()).decode()
    css += f"@font-face{{font-family:'{nome}';font-weight:{peso};src:url(data:font/woff2;base64,{b}) format('woff2')}}\n"
logo = Q.parent / "logo"
icona = "data:image/svg+xml;base64," + base64.b64encode((logo / "icona.svg").read_bytes()).decode()
marchio = "data:image/svg+xml;base64," + base64.b64encode((logo / "logo-scuro.svg").read_bytes()).decode()
pagina = (Q / "src.html").read_text("utf-8")
(Q / "index.html").write_text(pagina.replace("/*FONTS*/", css).replace("ICONA_SVG", icona).replace("LOGO_SVG", marchio), "utf-8")
