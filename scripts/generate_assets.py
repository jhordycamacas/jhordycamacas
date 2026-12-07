"""Generate every themed SVG asset used by the profile README.

Each asset is rendered twice, once per palette, into ``assets/<name>-dark.svg``
and ``assets/<name>-light.svg``. The README switches between them with
``<picture>`` + ``prefers-color-scheme``.

Run from anywhere:  python -I scripts/generate_assets.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONT = "'Segoe UI', Helvetica, Arial, sans-serif"

# ---------------------------------------------------------------------------
# Palettes (dark forest / light forest)
# ---------------------------------------------------------------------------

DARK = {
    "bg1": "#07130d", "bg2": "#0f2a1c",
    "primary": "#2d6a4f", "accent": "#52b788", "highlight": "#95d5b2",
    "text": "#e9f5ee", "muted": "#a7c4b5", "border": "#1f4d36",
    "surface1": "#0b1d14", "surface2": "#102b1e",
    "chip_bg": "#163a29", "chip_text": "#b7e4c7",
    "grad1": "#52b788", "grad2": "#95d5b2",
    "glow": "#2d6a4f", "glow_op": "0.55",
    "floor": "#52b788", "floor_op": "0.14",
    "net": "#95d5b2", "net_op": "0.30", "flow": "#52b788", "node": "#95d5b2",
    "shadow": "#000000", "shadow_op": "0.45",
    "metal1": "#cfdcd4", "metal2": "#5d7266", "bezel": "#22302a",
    "base_edge": "#3b4b42", "keyboard": "#15221b", "keys": "#8fa79a",
    "screen1": "#06100b", "screen2": "#143826",
    "code": ["#95d5b2", "#e9f5ee", "#52b788", "#b7e4c7", "#74c69d", "#d8f3dc"],
    "bars": "#52b788", "line": "#d8f3dc",
    "db_body": "#2d6a4f", "db_top": "#74c69d", "db_ring": "#07130d",
    "chip_top": "#b7e4c7", "chip_left": "#40916c", "chip_right": "#2d6a4f",
    "chip_label": "#081c15",
    "card_fill": "#0f2a1c", "ring_track": "#1f4d36", "ring": "#95d5b2",
    "icon": "#52b788", "icon2": "#95d5b2",
}

LIGHT = {
    "bg1": "#f4faf6", "bg2": "#dceee3",
    "primary": "#1b4332", "accent": "#2d6a4f", "highlight": "#40916c",
    "text": "#0b2418", "muted": "#3d5a4a", "border": "#a9cfb9",
    "surface1": "#ffffff", "surface2": "#eef7f1",
    "chip_bg": "#d8eee0", "chip_text": "#1b4332",
    "grad1": "#1b4332", "grad2": "#40916c",
    "glow": "#74c69d", "glow_op": "0.45",
    "floor": "#2d6a4f", "floor_op": "0.12",
    "net": "#40916c", "net_op": "0.30", "flow": "#2d6a4f", "node": "#40916c",
    "shadow": "#1b4332", "shadow_op": "0.18",
    "metal1": "#eef3f0", "metal2": "#8a9c92", "bezel": "#3c4a42",
    "base_edge": "#6f8178", "keyboard": "#2a3832", "keys": "#a9bdb2",
    "screen1": "#0b2418", "screen2": "#1b4332",
    "code": ["#95d5b2", "#e9f5ee", "#74c69d", "#b7e4c7", "#52b788", "#d8f3dc"],
    "bars": "#74c69d", "line": "#d8f3dc",
    "db_body": "#2d6a4f", "db_top": "#95d5b2", "db_ring": "#0b2418",
    "chip_top": "#95d5b2", "chip_left": "#2d6a4f", "chip_right": "#1b4332",
    "chip_label": "#081c15",
    "card_fill": "#ffffff", "ring_track": "#d8eee0", "ring": "#2d6a4f",
    "icon": "#2d6a4f", "icon2": "#40916c",
}

THEMES = {"dark": DARK, "light": LIGHT}


def gradients(p):
    """Shared background + accent gradients."""
    return (
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg2"]}"/></linearGradient>\n'
        f'    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{p["grad1"]}"/><stop offset="1" stop-color="{p["grad2"]}"/></linearGradient>'
    )


# ---------------------------------------------------------------------------
# Banner
# ---------------------------------------------------------------------------

def banner(p):
    c = p["code"]
    label = "Jhordy Camacas - Software Developer, AI Engineer and Data Engineer"
    net = "M40 40L130 25L200 62L290 30L385 55M130 25L110 85L200 62L290 95L385 55M40 40L110 85M290 30L290 95"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" width="1200" height="400" role="img" aria-label="{label}">
  <defs>
    {gradients(p)}
    <linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{p["metal1"]}"/><stop offset="1" stop-color="{p["metal2"]}"/></linearGradient>
    <linearGradient id="screen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["screen1"]}"/><stop offset="1" stop-color="{p["screen2"]}"/></linearGradient>
    <radialGradient id="glow"><stop offset="0" stop-color="{p["glow"]}" stop-opacity="{p["glow_op"]}"/><stop offset="1" stop-color="{p["glow"]}" stop-opacity="0"/></radialGradient>
    <clipPath id="card"><rect width="1200" height="400" rx="20"/></clipPath>
  </defs>
  <style>
    .float {{ animation: float 6s ease-in-out infinite; }}
    .late {{ animation-delay: -3s; }}
    @keyframes float {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-8px); }} }}
    .flow {{ stroke-dasharray: 6 10; animation: flow 2.5s linear infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -32; }} }}
    .pulse circle {{ animation: pulse 2.4s ease-in-out infinite; }}
    .pulse circle:nth-child(2n) {{ animation-delay: -0.8s; }}
    .pulse circle:nth-child(3n) {{ animation-delay: -1.6s; }}
    @keyframes pulse {{ 0%, 100% {{ fill-opacity: 0.35; }} 50% {{ fill-opacity: 1; }} }}
    .bar {{ transform-box: fill-box; transform-origin: left; animation: bar 1.4s ease-out both; }}
    @keyframes bar {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    .fadein {{ animation: fadein 1.2s ease-out both; }}
    .d1 {{ animation-delay: 0.3s; }}
    .d2 {{ animation-delay: 0.9s; }}
    @keyframes fadein {{ from {{ opacity: 0; transform: translateX(-12px); }} to {{ opacity: 1; transform: translateX(0); }} }}
    .cursor {{ animation: blink 1s step-end infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .float, .flow, .pulse circle, .bar, .fadein, .cursor {{ animation: none; }} }}
  </style>

  <g clip-path="url(#card)">
    <rect width="1200" height="400" fill="url(#bg)"/>
    <rect x="0.75" y="0.75" width="1198.5" height="398.5" rx="20" fill="none" stroke="{p["border"]}" stroke-width="1.5"/>
    <!-- perspective floor -->
    <g stroke="{p["floor"]}" stroke-opacity="{p["floor_op"]}" fill="none">
      <path d="M0 300H1200M0 322H1200M0 350H1200M0 386H1200"/>
      <path d="M600 270L-300 400M600 270L-80 400M600 270L140 400M600 270L360 400M600 270L580 400M600 270L800 400M600 270L1020 400M600 270L1240 400M600 270L1480 400"/>
    </g>
    <ellipse cx="900" cy="210" rx="330" ry="230" fill="url(#glow)"/>
    <!-- neural network -->
    <g stroke="{p["net"]}" stroke-opacity="{p["net_op"]}" fill="none"><path d="{net}"/></g>
    <g stroke="{p["flow"]}" stroke-opacity="0.9" stroke-width="2" fill="none" class="flow"><path d="{net}"/></g>
    <g fill="{p["node"]}" fill-opacity="0.8" class="pulse">
      <circle cx="40" cy="40" r="4"/><circle cx="130" cy="25" r="5"/><circle cx="110" cy="85" r="3"/><circle cx="200" cy="62" r="6"/>
      <circle cx="290" cy="30" r="4"/><circle cx="290" cy="95" r="3"/><circle cx="385" cy="55" r="5"/>
    </g>
  </g>

  <!-- title -->
  <g font-family="{FONT}">
    <text x="70" y="180" font-size="74" font-weight="800" fill="{p["text"]}" textLength="560" lengthAdjust="spacingAndGlyphs" class="fadein">Jhordy Camacas</text>
    <text x="70" y="244" font-size="44" font-weight="700" fill="{p["accent"]}" class="fadein d1">Software Developer<tspan class="cursor" fill="{p["highlight"]}">_</tspan></text>
    <rect x="70" y="264" width="400" height="5" rx="2.5" fill="url(#accent)" class="bar"/>
    <text x="70" y="318" font-size="32" font-weight="600" fill="{p["muted"]}" class="fadein d2">AI Engineer  ·  Data Engineer</text>
  </g>

  <!-- 3D laptop -->
  <ellipse cx="900" cy="355" rx="240" ry="20" fill="{p["shadow"]}" fill-opacity="{p["shadow_op"]}"/>
  <polygon points="768,70 1055,52 1068,66 1068,254 1055,262" fill="{p["bezel"]}"/>
  <polygon points="755,82 1055,64 1055,262 755,274" fill="url(#metal)"/>
  <polygon points="765,92 1045,75 1045,252 765,263" fill="url(#screen)"/>
  <g transform="translate(765 92) skewY(-3.4)">
    <circle cx="16" cy="15" r="5" fill="#ff5f56"/><circle cx="33" cy="15" r="5" fill="#ffbd2e"/><circle cx="50" cy="15" r="5" fill="#27c93f"/>
    <g stroke-width="7" stroke-linecap="round">
      <path d="M20 45H75" stroke="{c[0]}"/><path d="M87 45H150" stroke="{c[1]}"/>
      <path d="M36 66H110" stroke="{c[2]}"/><path d="M122 66H160" stroke="{c[3]}"/>
      <path d="M36 87H88" stroke="{c[4]}"/><path d="M100 87H140" stroke="{c[5]}"/>
      <path d="M20 108H60" stroke="{c[1]}"/>
    </g>
    <g fill="{p["bars"]}">
      <rect x="185" y="115" width="14" height="35"/><rect x="206" y="92" width="14" height="58"/><rect x="227" y="104" width="14" height="46"/><rect x="248" y="68" width="14" height="82"/>
    </g>
    <polyline points="22,150 52,133 80,141 112,119 150,128" fill="none" stroke="{p["line"]}" stroke-width="4"/>
  </g>
  <polygon points="755,274 1055,262 1140,318 715,338" fill="url(#metal)"/>
  <polygon points="715,338 1140,318 1140,330 715,352" fill="{p["base_edge"]}"/>
  <polygon points="778,281 1040,271 1087,303 756,317" fill="{p["keyboard"]}"/>
  <g stroke="{p["keys"]}" stroke-opacity="0.55" stroke-width="3" stroke-dasharray="13 5" fill="none">
    <path d="M778 287L1046 277M773 295L1058 284M768 303L1069 291M763 311L1079 299"/>
  </g>
  <polygon points="868,320 960,316 975,328 862,333" fill="{p["keys"]}" fill-opacity="0.7"/>

  <!-- database cube -->
  <g class="float">
    <path d="M660 96v52c0 9 18 16 40 16s40-7 40-16V96" fill="{p["db_body"]}"/>
    <ellipse cx="700" cy="96" rx="40" ry="16" fill="{p["db_top"]}"/>
    <path d="M660 114c0 9 18 16 40 16s40-7 40-16M660 131c0 9 18 16 40 16s40-7 40-16" fill="none" stroke="{p["db_ring"]}" stroke-opacity="0.45" stroke-width="3"/>
  </g>
  <!-- AI chip -->
  <g class="float late">
    <polygon points="1100,80 1140,60 1180,80 1140,100" fill="{p["chip_top"]}"/>
    <polygon points="1100,80 1140,100 1140,146 1100,126" fill="{p["chip_left"]}"/>
    <polygon points="1180,80 1140,100 1140,146 1180,126" fill="{p["chip_right"]}"/>
    <text x="1140" y="86" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="18" font-weight="800" fill="{p["chip_label"]}">AI</text>
  </g>
  <!-- chart card -->
  <g class="float late">
    <rect x="1095" y="190" width="80" height="64" rx="10" fill="{p["card_fill"]}" stroke="{p["accent"]}" stroke-opacity="0.6"/>
    <circle cx="1135" cy="222" r="19" fill="none" stroke="{p["ring_track"]}" stroke-width="9"/>
    <path d="M1135 203a19 19 0 1 1-18 25" fill="none" stroke="{p["ring"]}" stroke-width="9"/>
  </g>
  <!-- code chip -->
  <g class="float">
    <rect x="650" y="215" width="74" height="48" rx="10" fill="{p["card_fill"]}" stroke="{p["highlight"]}" stroke-opacity="0.7"/>
    <text x="687" y="248" text-anchor="middle" font-family="Consolas, monospace" font-size="24" fill="{p["accent"]}">&lt;/&gt;</text>
  </g>
</svg>
"""


# ---------------------------------------------------------------------------
# Section titles
# ---------------------------------------------------------------------------

TITLES = {
    "title-sobre-mi": "Sobre mí",
    "title-proyectos": "Proyectos destacados",
    "title-experiencia": "Experiencia",
    "title-tecnologias": "Tecnologías",
    "title-estadisticas": "Estadísticas",
}


def title(p, text):
    t = escape(text)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 64" width="600" height="64" role="img" aria-label="{t}">
  <defs>
    {gradients(p)}
  </defs>
  <rect x="0.75" y="0.75" width="598.5" height="62.5" rx="12" fill="url(#bg)" stroke="{p["border"]}" stroke-width="1.5"/>
  <rect x="12" y="16" width="4" height="32" rx="2" fill="{p["accent"]}"/>
  <text x="28" y="40" font-family="{FONT}" font-size="28" font-weight="800" fill="{p["text"]}">{t}</text>
  <rect x="28" y="50" width="120" height="4" rx="2" fill="url(#accent)"/>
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
    "btn-correo": ("Correo", icon_mail),
    "btn-ingles": ("Inglés B2", icon_globe),
}


def button(p, text, icon):
    w = round(46 + len(text) * 7.8 + 16)
    t = escape(text)
    label = escape(text.replace("→", "").strip())
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 40" width="{w}" height="40" role="img" aria-label="{label}">
  <defs>
    {gradients(p)}
  </defs>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="38.5" rx="10" fill="url(#bg)" stroke="url(#accent)" stroke-width="1.5"/>
  {icon(p)}
  <text x="44" y="25.5" font-family="{FONT}" font-size="15" font-weight="600" fill="{p["text"]}" letter-spacing="0.3">{t}</text>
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
            "WhatsApp. Tema claro u oscuro. En desarrollo.",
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
    chips, x = [], 28
    for chip in data["chips"]:
        w = round(len(chip) * 7.4 + 24)
        chips.append(
            f'    <rect x="{x}" y="172" width="{w}" height="26" rx="13" fill="{p["chip_bg"]}" stroke="{p["border"]}"/>'
            f'<text x="{x + w / 2}" y="189.5" text-anchor="middle">{escape(chip)}</text>'
        )
        x += w + 8
    chips_svg = "\n".join(chips)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CARD_W} {CARD_H}" width="{CARD_W}" height="{CARD_H}" role="img" aria-label="{t}">
  <defs>
    {gradients(p)}
    <linearGradient id="surface" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["surface1"]}"/><stop offset="1" stop-color="{p["surface2"]}"/></linearGradient>
    <clipPath id="clip"><rect width="{CARD_W}" height="{CARD_H}" rx="16"/></clipPath>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="{CARD_W}" height="{CARD_H}" fill="url(#surface)"/>
    <rect width="{CARD_W}" height="5" fill="url(#accent)"/>
  </g>
  <rect x="0.75" y="0.75" width="{CARD_W - 1.5}" height="{CARD_H - 1.5}" rx="16" fill="none" stroke="{p["border"]}" stroke-width="1.5"/>
  <!-- folder icon -->
  <path d="M28 34a4 4 0 0 1 4-4h8l4 4h12a4 4 0 0 1 4 4v14a4 4 0 0 1-4 4H32a4 4 0 0 1-4-4z" fill="none" stroke="{p["icon"]}" stroke-width="2.2" stroke-linejoin="round"/>
  <text x="72" y="51" font-family="{FONT}" font-size="22" font-weight="800" fill="{p["text"]}">{t}</text>
  <g font-family="{FONT}" font-size="15" fill="{p["muted"]}">
{desc}
  </g>
  <g font-family="{FONT}" font-size="12.5" font-weight="600" fill="{p["chip_text"]}">
{chips_svg}
  </g>
  <text x="{CARD_W - 28}" y="190" text-anchor="end" font-family="{FONT}" font-size="14" font-weight="700" fill="{p["accent"]}">Ver proyecto →</text>
</svg>
"""


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def build():
    assets = {"banner": banner}
    for name, text in TITLES.items():
        assets[name] = lambda p, text=text: title(p, text)
    for name, (text, icon) in BUTTONS.items():
        assets[name] = lambda p, text=text, icon=icon: button(p, text, icon)
    for name, data in CARDS.items():
        assets[name] = lambda p, data=data: card(p, data)
    return assets


def main():
    ASSETS.mkdir(exist_ok=True)
    count = 0
    for name, render in build().items():
        for theme, palette in THEMES.items():
            out = ASSETS / f"{name}-{theme}.svg"
            out.write_text(render(palette), encoding="utf-8", newline="\n")
            count += 1
    print(f"Generated {count} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
