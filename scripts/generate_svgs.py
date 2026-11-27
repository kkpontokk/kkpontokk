#!/usr/bin/env python3
"""Gera os SVGs do perfil GitHub de @kkpontokk.

Estilo: Neubrutalismo (bordas grossas, sombras duras sem blur, formas geometricas).
Paleta: Tokyo Night. Tipografia: Fira Code.

Uso:
    python3 scripts/generate_svgs.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)

# ---- Tokyo Night -----------------------------------------------------------
BG = "#1a1b26"
BG_CARD = "#1f2335"
BG_DEEP = "#16161e"
FG = "#c0caf5"
BLUE = "#7aa2f7"
CYAN = "#7dcfff"
PURPLE = "#bb9af7"
GREEN = "#9ece6a"
RED = "#f7768e"
YELLOW = "#e0af68"
MUTED = "#565f89"

# O & na URL do Google Fonts e protegido pelo CDATA (parse XML do SVG).
FONT_CSS = """<style><![CDATA[
  @import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;700;900&display=swap');
  text { font-family: 'Fira Code', 'Courier New', monospace; }
]]></style>"""

# Fallback de fonte como atributo de apresentacao: sobrevive mesmo se o GitHub
# remover a tag <style> do SVG.
FONT_ATTR = "font-family='Fira Code, Courier New, monospace'"


def hard_card(x, y, w, h, fill=BG_CARD, stroke=FG, shadow=BLUE, sw=6, off=12, rx=0):
    """Card neubrutalista: copia deslocada sem blur = sombra dura."""
    return (
        f'<rect x="{x + off}" y="{y + off}" width="{w}" height="{h}" rx="{rx}" fill="{shadow}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    )


def txt(x, y, value, size, fill=FG, weight=700, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
        f'font-weight="{weight}" {FONT_ATTR} text-anchor="{anchor}" {extra}>'
        f'{escape(value)}</text>'
    )


def svg(w, h, body, label):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
        f'{FONT_CSS}'
        f'<rect width="{w}" height="{h}" fill="{BG}"/>'
        f'{body}'
        f'</svg>\n'
    )


def write(name, content):
    # UTF-8 explicito para nao corromper acentos/blocos unicode.
    (OUT / name).open("w", encoding="utf-8").write(content)
    print(f"  ok  assets/{name}")


def banner():
    body = [
        # decoracao geometrica no canto superior direito
        f'<rect x="944" y="70" width="40" height="40" fill="{RED}" stroke="{FG}" stroke-width="4"/>',
        f'<circle cx="1034" cy="92" r="24" fill="{PURPLE}" stroke="{FG}" stroke-width="4"/>',
        f'<rect x="1010" y="146" width="62" height="26" fill="{YELLOW}" stroke="{FG}" stroke-width="4"/>',
        # card principal
        hard_card(48, 48, 1104, 284, shadow=BLUE),
        txt(88, 112, "// PERFIL_GITHUB", 22, MUTED, 700),
        # sombra dura do titulo
        txt(94, 236, "kkpontokk", 96, BLUE, 900),
        txt(88, 230, "kkpontokk", 96, FG, 900),
        txt(92, 292, "> C# / Python / HTML // JRPG + fighting games", 30, GREEN, 700),
        # trilhos decorativos
        f'<rect x="88" y="304" width="120" height="6" fill="{RED}"/>',
        f'<rect x="216" y="304" width="46" height="6" fill="{YELLOW}"/>',
    ]
    write("banner.svg", svg(1200, 380, "".join(body), "Banner do perfil de kkpontokk"))


def about():
    body = [
        hard_card(24, 24, 1032, 430, shadow=PURPLE),
        # etiqueta
        f'<rect x="56" y="56" width="196" height="52" fill="{PURPLE}" stroke="{FG}" stroke-width="4"/>',
        txt(76, 94, "SOBRE", 28, BG, 900),
        txt(968, 94, "// 01-04", 20, MUTED, 700, anchor="end"),
        txt(60, 184, "> codigo: C#, Python, HTML, Office.", 32, FG, 700),
        txt(60, 254, "> jogos: Limbus, Guilty Gear, P3R.", 32, CYAN, 700),
        txt(60, 324, "> som: Ado, J-pop, animes e cartas.", 32, GREEN, 700),
        txt(60, 394, "> fora: musculacao, luta, Sudoku.", 32, YELLOW, 700),
    ]
    write("about.svg", svg(1080, 478, "".join(body), "Sobre kkpontokk"))


def extras():
    body = [hard_card(24, 20, 1032, 320, shadow=CYAN)]

    def chip(x, y, label, color, size=22):
        # Largura calculada pelo tamanho da string: evita texto vazando do card.
        w = max(150, int(len(label) * size * 0.62) + 52)
        h = 58
        html = hard_card(x, y, w, h, fill=BG_DEEP, stroke=color, shadow=color, sw=4, off=6)
        html += txt(x + w // 2, y + 37, label, size, color, 700, anchor="middle")
        return html, w

    rows = [
        (66, 84, "// STACK", ["C#", "PYTHON", "HTML", "OFFICE"], BLUE),
        (196, 214, "// FORA DO CODIGO",
         ["ADO", "LIMBUS COMPANY", "GUILTY GEAR", "PERSONA 3R", "SUDOKU"], PURPLE),
    ]
    for label_y, chip_y, label, labels, color in rows:
        body.append(txt(56, label_y, label, 20, MUTED, 700))
        x = 56
        for i, name in enumerate(labels):
            piece, w = chip(x, chip_y, name, [BLUE, PURPLE, GREEN, YELLOW, RED][i % 5])
            body.append(piece)
            x += w + 12

    write("extras.svg", svg(1080, 360, "".join(body), "Stack e interesses de kkpontokk"))


def footer():
    chips = [
        (40, CYAN, "GITHUB"),
        (390, PURPLE, "C# + PYTHON"),
        (740, GREEN, "ADO ON REPEAT"),
    ]
    body = []
    for x, color, label in chips:
        body.append(hard_card(x, 26, 300, 72, stroke=color, shadow=color, sw=4, off=8))
        body.append(txt(x + 150, 74, label, 27, color, 900, anchor="middle"))
    write("footer.svg", svg(1080, 132, "".join(body), "Links de contato"))


if __name__ == "__main__":
    print("Gerando SVGs (Neubrutalismo / Tokyo Night / Fira Code):")
    banner()
    about()
    extras()
    footer()
    print("Pronto.")
