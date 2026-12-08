"""Generate every themed SVG asset used by the profile README.

Each asset is rendered twice, once per palette, into ``assets/<name>-dark.svg``
and ``assets/<name>-light.svg``. The README switches between them with
``<picture>`` + ``prefers-color-scheme``.

The banner embeds the photos in ``assets/photos/`` as base64 so GitHub can
render them inside an ``<img>`` (external references are blocked there).
Photo credits live in the README footer and in ``docs/MANTENIMIENTO.md``.

Run from anywhere:  python -I scripts/generate_assets.py
"""

import base64
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
PHOTOS = ASSETS / "photos"
SANS = "'Segoe UI', 'Inter', Helvetica, Arial, sans-serif"
SERIF = "'Cormorant Garamond', Georgia, 'Times New Roman', serif"

# ---------------------------------------------------------------------------
# Palettes: soft jade (dark / light)
# ---------------------------------------------------------------------------

DARK = {
    "bg1": "#111b18", "bg2": "#16241f",
    "accent": "#8cc7ae", "highlight": "#c4e3d5",
    "text": "#eef4f1", "muted": "#a9bcb4", "border": "#2b3d36",
    "surface1": "#131e1b", "surface2": "#18271f",
    "chip_bg": "#1d2e28", "chip_text": "#c4e3d5",
    "icon": "#8cc7ae", "tile": "#1a2a24",
}

LIGHT = {
    "bg1": "#f8fbf9", "bg2": "#eaf3ee",
    "accent": "#3f7d66", "highlight": "#6aa58c",
    "text": "#1b2a25", "muted": "#55675f", "border": "#cfe0d8",
    "surface1": "#ffffff", "surface2": "#f3f8f5",
    "chip_bg": "#e6f1ec", "chip_text": "#2c5b4a",
    "icon": "#3f7d66", "tile": "#f1f7f4",
}

THEMES = {"dark": DARK, "light": LIGHT}


def gradients(p):
    return (
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg2"]}"/></linearGradient>'
        f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{p["accent"]}"/><stop offset="1" stop-color="{p["highlight"]}"/></linearGradient>'
    )


def chips_row(p, chips, x, y, size=12.5):
    out = []
    for chip in chips:
        w = round(len(chip) * size * 0.6 + 24)
        out.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="{p["chip_bg"]}" stroke="{p["border"]}"/>'
            f'<text x="{x + w / 2}" y="{y + 17.5}" text-anchor="middle">{escape(chip)}</text>'
        )
        x += w + 8
    return "\n    ".join(out)


# ---------------------------------------------------------------------------
# Banner: Ecuador photos with crossfade + Ken Burns
# ---------------------------------------------------------------------------

BANNER_W, BANNER_H = 1280, 440
SLIDE_SECONDS = 7

# (file, caption) in display order
SLIDES = [
    ("chimborazo", "Volcán Chimborazo"),
    ("cotopaxi", "Volcán Cotopaxi"),
    ("quito", "Centro histórico de Quito"),
    ("quilotoa", "Laguna del Quilotoa"),
]


def photo_uri(name):
    data = base64.b64encode((PHOTOS / f"{name}.jpg").read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{data}"


def banner(p):
    n = len(SLIDES)
    cycle = n * SLIDE_SECONDS
    slides = []
    for i, (name, caption) in enumerate(SLIDES):
        # offset by 1.5 s so the previous slide has fully faded out at t=0
        delay = -((n - i) % n) * SLIDE_SECONDS - 1.5
        kb = "kbA" if i % 2 == 0 else "kbB"
        slides.append(
            f'<g class="slide" style="animation-delay:{delay}s">'
            f'<image class="{kb}" style="animation-delay:{delay}s" href="{photo_uri(name)}" '
            f'width="{BANNER_W}" height="{BANNER_H}" preserveAspectRatio="xMidYMid slice"/>'
            f'<text x="{BANNER_W - 40}" y="{BANNER_H - 36}" text-anchor="end" class="caption">{escape(caption)}</text>'
            f'</g>'
        )
    slides_svg = "\n    ".join(slides)
    # fade keyframes in percent of the full cycle
    show = 100 / n
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BANNER_W} {BANNER_H}" width="{BANNER_W}" height="{BANNER_H}" role="img" aria-label="Jhordy Camacas, desarrollador de software en Ecuador">
  <defs>
    {gradients(p)}
    <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#0c1512" stop-opacity="0.92"/>
      <stop offset="0.45" stop-color="#0c1512" stop-opacity="0.6"/>
      <stop offset="0.8" stop-color="#0c1512" stop-opacity="0.08"/>
    </linearGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0.6" stop-color="#0c1512" stop-opacity="0"/>
      <stop offset="1" stop-color="#0c1512" stop-opacity="0.7"/>
    </linearGradient>
    <clipPath id="frame"><rect width="{BANNER_W}" height="{BANNER_H}" rx="20"/></clipPath>
  </defs>
  <style>
    .slide {{ opacity: 0; animation: fade {cycle}s linear infinite; }}
    @keyframes fade {{
      0% {{ opacity: 1; }} {show:.2f}% {{ opacity: 1; }} {show + 5:.2f}% {{ opacity: 0; }}
      {100 - 4:.2f}% {{ opacity: 0; }} 100% {{ opacity: 1; }}
    }}
    .kbA, .kbB {{ transform-box: fill-box; transform-origin: center; animation: kbA {cycle}s linear infinite; }}
    .kbB {{ animation-name: kbB; }}
    @keyframes kbA {{
      0% {{ transform: scale(1.12) translate(0, 0); }}
      {show + 5:.2f}% {{ transform: scale(1.0) translate(-1.5%, -1%); }}
      {show + 6:.2f}% {{ transform: scale(1.16) translate(0, 0); }}
      100% {{ transform: scale(1.12) translate(0, 0); }}
    }}
    @keyframes kbB {{
      0% {{ transform: scale(1.0) translate(1.5%, 0); }}
      {show + 5:.2f}% {{ transform: scale(1.12) translate(-1%, -1%); }}
      {show + 6:.2f}% {{ transform: scale(1.0) translate(1.5%, 0); }}
      100% {{ transform: scale(1.0) translate(1.5%, 0); }}
    }}
    .caption {{ font-family: {SANS}; font-size: 15px; font-weight: 600; letter-spacing: 1.5px; fill: #eef4f1; fill-opacity: 0.85; }}
    .prog {{ animation-delay: -1.5s; transform-box: fill-box; transform-origin: left; animation: prog {SLIDE_SECONDS}s linear infinite; }}
    @keyframes prog {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    @media (prefers-reduced-motion: reduce) {{
      .slide, .kbA, .kbB, .prog {{ animation: none; }}
      .slide:first-of-type {{ opacity: 1; }}
    }}
  </style>

  <g clip-path="url(#frame)">
    <rect width="{BANNER_W}" height="{BANNER_H}" fill="#0c1512"/>
    {slides_svg}
    <rect width="{BANNER_W}" height="{BANNER_H}" fill="url(#shade)"/>
    <rect width="{BANNER_W}" height="{BANNER_H}" fill="url(#floor)"/>

    <g>
      <rect x="72" y="118" width="36" height="2" fill="#8cc7ae"/>
      <text x="120" y="124" font-family="{SANS}" font-size="14" font-weight="600" letter-spacing="3.5" fill="#c4e3d5">ECUADOR · SOFTWARE DEVELOPER</text>
    </g>
    <text x="70" y="200" font-family="{SERIF}" font-size="72" font-weight="600" fill="#f4f8f6">Jhordy Camacas</text>
    <text x="72" y="248" font-family="{SANS}" font-size="22" fill="#d6e6df">Desarrollo web, móvil y de escritorio · Pagos digitales · Datos</text>
    <g font-family="{SANS}" font-size="15" font-weight="600" fill="#eef4f1">
      <rect x="72" y="282" width="196" height="34" rx="17" fill="#ffffff" fill-opacity="0.08" stroke="#8cc7ae" stroke-opacity="0.6"/>
      <circle cx="92" cy="299" r="5" fill="#8cc7ae"/>
      <text x="106" y="304">Developer en Solnus</text>
      <rect x="280" y="282" width="252" height="34" rx="17" fill="#ffffff" fill-opacity="0.08" stroke="#ffffff" stroke-opacity="0.25"/>
      <text x="300" y="304">Ing. Ciencias de la Computación</text>
    </g>

    <rect x="0" y="{BANNER_H - 4}" width="{BANNER_W}" height="4" fill="#ffffff" fill-opacity="0.12"/>
    <rect class="prog" x="0" y="{BANNER_H - 4}" width="{BANNER_W}" height="4" fill="url(#accent)"/>
  </g>
  <rect x="0.75" y="0.75" width="{BANNER_W - 1.5}" height="{BANNER_H - 1.5}" rx="20" fill="none" stroke="{p["border"]}" stroke-width="1.5"/>
</svg>
"""


# ---------------------------------------------------------------------------
# Buttons
# ---------------------------------------------------------------------------

def icon_linkedin(p):
    return ('<rect x="14" y="10" width="20" height="20" rx="4" fill="#0A66C2"/>'
            '<text x="24" y="25" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="800" fill="#fff">in</text>')


def icon_mail(p):
    return (f'<rect x="14" y="12" width="20" height="16" rx="3" fill="none" stroke="{p["icon"]}" stroke-width="2"/>'
            f'<path d="M15 14l9 7 9-7" fill="none" stroke="{p["icon"]}" stroke-width="2" stroke-linejoin="round"/>')


def icon_globe(p):
    s = p["icon"]
    return (f'<circle cx="24" cy="20" r="9.5" fill="none" stroke="{s}" stroke-width="2"/>'
            f'<ellipse cx="24" cy="20" rx="4" ry="9.5" fill="none" stroke="{s}" stroke-width="1.6"/>'
            f'<path d="M14.5 20h19" stroke="{s}" stroke-width="1.6"/>')


BUTTONS = {
    "btn-linkedin": ("LinkedIn", icon_linkedin),
    "btn-correo": ("Escríbeme", icon_mail),
    "btn-ingles": ("Inglés B2", icon_globe),
}


def button(p, text, icon):
    w = round(46 + len(text) * 7.8 + 16)
    t = escape(text)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 40" width="{w}" height="40" role="img" aria-label="{t}">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="38.5" rx="20" fill="{p["surface1"]}" stroke="{p["border"]}" stroke-width="1.5"/>
  {icon(p)}
  <text x="44" y="25.5" font-family="{SANS}" font-size="15" font-weight="600" fill="{p["text"]}" letter-spacing="0.3">{t}</text>
</svg>
"""


# ---------------------------------------------------------------------------
# Experience card
# ---------------------------------------------------------------------------

EXP_W, EXP_H = 960, 300

PRODUCTS = [
    ("PagoBox Desktop", "Cobros con OCR, QR y", "enlaces de pago"),
    ("PagoBox Móvil", "NFC, push y reportes", "en tiempo real"),
    ("Chatbot WhatsApp", "Servicio independiente", "con agenda de citas"),
    ("ERP Billing", "Agenda médica y", "recordatorios"),
]


def experience(p):
    tiles, x = [], 40
    tw = (EXP_W - 80 - 3 * 16) / 4
    for name, l1, l2 in PRODUCTS:
        tiles.append(
            f'<rect x="{x:.1f}" y="150" width="{tw:.1f}" height="92" rx="12" fill="{p["tile"]}" stroke="{p["border"]}"/>'
            f'<rect x="{x + 16:.1f}" y="166" width="22" height="3" rx="1.5" fill="{p["accent"]}"/>'
            f'<text x="{x + 16:.1f}" y="192" font-size="16" font-weight="700" fill="{p["text"]}">{escape(name)}</text>'
            f'<text x="{x + 16:.1f}" y="213" font-size="13" fill="{p["muted"]}">{escape(l1)}</text>'
            f'<text x="{x + 16:.1f}" y="230" font-size="13" fill="{p["muted"]}">{escape(l2)}</text>'
        )
        x += tw + 16
    tiles_svg = "\n    ".join(tiles)
    chips = chips_row(p, ["Python", "Django REST", "React Native", "PySide6", "PostgreSQL", "OCR"], 40, 258)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {EXP_W} {EXP_H}" width="{EXP_W}" height="{EXP_H}" role="img" aria-label="Solnus Technology, desarrollador de software, julio 2026 a la actualidad">
  <defs>
    {gradients(p)}
    <linearGradient id="surface" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["surface1"]}"/><stop offset="1" stop-color="{p["surface2"]}"/></linearGradient>
  </defs>
  <style>
    .live {{ animation: live 2.4s ease-in-out infinite; }}
    @keyframes live {{ 0%, 100% {{ opacity: 0.35; }} 50% {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .live {{ animation: none; }} }}
  </style>
  <rect x="0.75" y="0.75" width="{EXP_W - 1.5}" height="{EXP_H - 1.5}" rx="18" fill="url(#surface)" stroke="{p["border"]}" stroke-width="1.5"/>
  <rect x="40" y="36" width="64" height="64" rx="16" fill="{p["chip_bg"]}" stroke="{p["border"]}"/>
  <text x="72" y="81" text-anchor="middle" font-family="{SERIF}" font-size="38" font-weight="700" fill="{p["accent"]}">S</text>
  <g font-family="{SANS}">
    <text x="124" y="62" font-size="24" font-weight="700" fill="{p["text"]}">Desarrollador de Software</text>
    <text x="124" y="90" font-size="16" fill="{p["muted"]}">Solnus Technology · Ecuador · Software de facturación y pagos</text>
    <rect x="{EXP_W - 220}" y="44" width="180" height="32" rx="16" fill="{p["chip_bg"]}" stroke="{p["border"]}"/>
    <circle class="live" cx="{EXP_W - 200}" cy="60" r="5" fill="{p["accent"]}"/>
    <text x="{EXP_W - 186}" y="65" font-size="14" font-weight="600" fill="{p["chip_text"]}">Jul 2026 – Presente</text>
    <text x="40" y="132" font-size="12" font-weight="700" letter-spacing="2.5" fill="{p["accent"]}">PRODUCTOS EN LOS QUE TRABAJO</text>
    {tiles_svg}
  </g>
  <g font-family="{SANS}" font-size="12.5" font-weight="600" fill="{p["chip_text"]}">
    {chips}
  </g>
</svg>
"""


# ---------------------------------------------------------------------------
# Project cards
# ---------------------------------------------------------------------------

CARDS = {
    "card-aquarium": {
        "title": "Exotic D. Aquarium",
        "lines": [
            "Sitio web para un acuario de Loja: catálogo con",
            "buscador, fichas por producto y contacto por",
            "WhatsApp. Tema claro u oscuro.",
        ],
        "chips": ["JavaScript", "HTML", "CSS"],
    },
    "card-etl": {
        "title": "Pipeline ETL de streaming",
        "lines": [
            "Extracción, transformación y carga hacia una",
            "base de datos relacional, organizado por capas.",
        ],
        "chips": ["Scala 3", "JDBC", "MySQL"],
    },
}

CARD_W, CARD_H = 480, 220


def card(p, data):
    t = escape(data["title"])
    desc = "\n".join(
        f'    <text x="28" y="{94 + i * 22}">{escape(line)}</text>'
        for i, line in enumerate(data["lines"])
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CARD_W} {CARD_H}" width="{CARD_W}" height="{CARD_H}" role="img" aria-label="{t}">
  <defs>
    {gradients(p)}
    <linearGradient id="surface" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["surface1"]}"/><stop offset="1" stop-color="{p["surface2"]}"/></linearGradient>
  </defs>
  <rect x="0.75" y="0.75" width="{CARD_W - 1.5}" height="{CARD_H - 1.5}" rx="16" fill="url(#surface)" stroke="{p["border"]}" stroke-width="1.5"/>
  <rect x="28" y="28" width="28" height="3" rx="1.5" fill="url(#accent)"/>
  <text x="28" y="60" font-family="{SANS}" font-size="22" font-weight="700" fill="{p["text"]}">{t}</text>
  <g font-family="{SANS}" font-size="15" fill="{p["muted"]}">
{desc}
  </g>
  <g font-family="{SANS}" font-size="12.5" font-weight="600" fill="{p["chip_text"]}">
    {chips_row(p, data["chips"], 28, 172)}
  </g>
  <text x="{CARD_W - 28}" y="190" text-anchor="end" font-family="{SANS}" font-size="14" font-weight="700" fill="{p["accent"]}">Ver proyecto →</text>
</svg>
"""


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def build():
    assets = {"banner": banner, "experiencia-solnus": experience}
    for name, (text, icon) in BUTTONS.items():
        assets[name] = lambda p, text=text, icon=icon: button(p, text, icon)
    for name, data in CARDS.items():
        assets[name] = lambda p, data=data: card(p, data)
    return assets


def main():
    ASSETS.mkdir(exist_ok=True)
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    count = 0
    for name, render in build().items():
        for theme, palette in THEMES.items():
            out = ASSETS / f"{name}-{theme}.svg"
            out.write_text(render(palette), encoding="utf-8", newline="\n")
            count += 1
    print(f"Generated {count} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
