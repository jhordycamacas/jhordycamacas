"""Generate every themed, localized SVG asset used by the profile READMEs.

Each asset is rendered once per language and per palette into
``assets/<name>-<lang>-<theme>.svg`` (for example ``banner-es-dark.svg``).
``README.md`` (Spanish) and ``README.en.md`` (English) switch between the
themes with ``<picture>`` + ``prefers-color-scheme``.

The banner embeds the photos in ``assets/photos/`` as base64 so GitHub can
render them inside an ``<img>`` (external references are blocked there).
Photo credits live in the README footers and in ``docs/MANTENIMIENTO.md``.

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
LANGS = ("es", "en")

# ---------------------------------------------------------------------------
# Palettes: soft jade (dark / light)
# ---------------------------------------------------------------------------

DARK = {
    "name": "dark",
    # neutral graphite surfaces (GitHub dark family); jade only as accent
    "bg1": "#0d1117", "bg2": "#161b22",
    "accent": "#6e9c8a", "highlight": "#a3c2b5",
    "text": "#e6edf3", "muted": "#9198a1", "border": "#2a3038",
    "surface1": "#161b22", "surface2": "#12171e",
    "chip_bg": "#1f252d", "chip_text": "#d1d9e0",
    "icon": "#6e9c8a", "tile": "#1b2129", "frame": "#30363d",
}

LIGHT = {
    "name": "light",
    "bg1": "#f8fbf9", "bg2": "#eaf3ee",
    "accent": "#2f6f58", "highlight": "#5e9a83",
    "text": "#1b2a25", "muted": "#4e6158", "border": "#cfe0d8",
    "surface1": "#ffffff", "surface2": "#f2f8f5",
    "chip_bg": "#e6f1ec", "chip_text": "#245744",
    "icon": "#2f6f58", "tile": "#f5faf7", "frame": "#b9d3c7",
}

THEMES = {"dark": DARK, "light": LIGHT}


def gradients(p):
    return (
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg2"]}"/></linearGradient>'
        f'<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{p["accent"]}"/><stop offset="1" stop-color="{p["highlight"]}"/></linearGradient>'
        f'<linearGradient id="surface" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{p["surface1"]}"/><stop offset="1" stop-color="{p["surface2"]}"/></linearGradient>'
    )


def text_width(text, size):
    """Rough width of Segoe UI text, good enough to size pills."""
    return len(text) * size * 0.56


ICONS = ASSETS / "icons"

# chip label -> skillicons logo stored in assets/icons/<name>-<theme>.svg
LOGOS = {
    "Python": "python", "TypeScript": "ts", "JavaScript": "js", "Java": "java", "Scala": "scala",
    "Django": "django", "Django REST": "django", "PostgreSQL": "postgres", "MySQL": "mysql",
    "React Native": "react", "Angular": "angular", "HTML": "html", "CSS": "css",
    "PySide6": "qt", "AWS": "aws", "Docker": "docker", "Git": "git", "GitHub": "github",
}


def logo_uri(name, p):
    data = base64.b64encode((ICONS / f"{name}-{p['name']}.svg").read_bytes()).decode("ascii")
    return f"data:image/svg+xml;base64,{data}"


def chips_row(p, chips, x, y, size=12.5, logos=False):
    out = []
    for chip in chips:
        logo = LOGOS.get(chip) if logos else None
        pad = 24 if logo else 0
        w = round(text_width(chip, size) + 26 + pad)
        piece = f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="{p["chip_bg"]}" stroke="{p["border"]}"/>'
        if logo:
            piece += f'<image href="{logo_uri(logo, p)}" x="{x + 5}" y="{y + 4}" width="18" height="18"/>'
        piece += f'<text x="{x + pad + (w - pad) / 2 - (3 if logo else 0)}" y="{y + 17.5}" text-anchor="middle">{escape(chip)}</text>'
        out.append(piece)
        x += w + 8
    return "\n    ".join(out)


# ---------------------------------------------------------------------------
# Line illustrations (jade, gently animated, all centred on 0,0)
# ---------------------------------------------------------------------------

ANIM_CSS = """
    .swim { animation: swim 5s ease-in-out infinite alternate; }
    @keyframes swim { from { transform: translateX(-9px); } to { transform: translateX(9px); } }
    .bub { animation: bub 3s ease-in infinite; }
    .bub2 { animation-delay: -1.5s; }
    @keyframes bub { 0% { transform: translateY(0); opacity: 0; } 20% { opacity: 1; } 100% { transform: translateY(-24px); opacity: 0; } }
    .flow { stroke-dasharray: 4 5; animation: flow 1.2s linear infinite; }
    @keyframes flow { to { stroke-dashoffset: -18; } }
    .spin { transform-box: fill-box; transform-origin: center; animation: spin 8s linear infinite; }
    @keyframes spin { to { transform: rotate(360deg); } }
    .blink { transform-box: fill-box; transform-origin: center; animation: blink 4s infinite; }
    @keyframes blink { 0%, 92%, 100% { transform: scaleY(1); } 95% { transform: scaleY(0.1); } }
    .check { stroke-dasharray: 30; animation: check 3s ease-in-out infinite; }
    @keyframes check { 0% { stroke-dashoffset: 30; } 40%, 100% { stroke-dashoffset: 0; } }
    .float { animation: float 3s ease-in-out infinite; }
    @keyframes float { 0%, 100% { transform: translateY(2px); } 50% { transform: translateY(-3px); } }
    .dot { animation: dot 1.4s ease-in-out infinite; }
    .d2 { animation-delay: 0.2s; } .d3 { animation-delay: 0.4s; }
    @keyframes dot { 0%, 60%, 100% { opacity: 0.3; } 30% { opacity: 1; } }
    .wave { animation: wave 2s ease-out infinite; }
    .w2 { animation-delay: 0.5s; }
    @keyframes wave { 0% { opacity: 0; } 30% { opacity: 1; } 100% { opacity: 0; } }
    @media (prefers-reduced-motion: reduce) {
      .swim, .bub, .flow, .spin, .blink, .check, .float, .dot, .wave { animation: none; }
    }
"""


def ill_aquarium(p):
    a, bg = p["accent"], p["surface1"]
    return f'''<rect x="-34" y="-26" width="68" height="52" rx="9" fill="none" stroke="{a}" stroke-width="2.2"/>
      <path d="M-34 -12 q8.5 -5 17 0 t17 0 t17 0 t17 0" fill="none" stroke="{a}" stroke-width="1.6" stroke-opacity="0.6"/>
      <path d="M-26 20 q6 -5 10 0 M10 20 q5 -6 9 0" fill="none" stroke="{a}" stroke-width="1.8" stroke-linecap="round"/>
      <g class="swim"><ellipse cx="-2" cy="4" rx="11" ry="7" fill="{a}"/><path d="M8 4 l9 -6 v12 z" fill="{a}"/><circle cx="-7" cy="2" r="1.7" fill="{bg}"/></g>
      <circle class="bub" cx="-16" cy="2" r="2" fill="none" stroke="{a}" stroke-width="1.3"/>
      <circle class="bub bub2" cx="-12" cy="6" r="1.5" fill="none" stroke="{a}" stroke-width="1.2"/>'''


def ill_etl(p):
    a, bg = p["accent"], p["surface1"]
    return f'''<rect x="-46" y="-15" width="22" height="30" rx="3" fill="{bg}" stroke="{a}" stroke-width="2"/>
      <path d="M-41 -7 h12 M-41 -1 h12 M-41 5 h8" stroke="{a}" stroke-width="1.6" stroke-linecap="round"/>
      <path class="flow" d="M-22 0 H-14" stroke="{a}" stroke-width="2"/>
      <g class="spin"><circle cx="0" cy="0" r="12" fill="none" stroke="{a}" stroke-width="2" stroke-dasharray="5 3"/></g>
      <circle cx="0" cy="0" r="5" fill="{a}"/>
      <path class="flow" d="M14 0 H25" stroke="{a}" stroke-width="2"/>
      <path d="M27 -10 v20 a11 4 0 0 0 22 0 v-20" fill="{bg}" stroke="{a}" stroke-width="2"/>
      <ellipse cx="38" cy="-10" rx="11" ry="4" fill="{bg}" stroke="{a}" stroke-width="2"/>
      <path d="M27 0 a11 4 0 0 0 22 0" fill="none" stroke="{a}" stroke-width="1.5" stroke-opacity="0.6"/>'''


def ill_agent(p):
    a, bg = p["accent"], p["surface1"]
    return f'''<line x1="-14" y1="-22" x2="-14" y2="-30" stroke="{a}" stroke-width="2"/><circle cx="-14" cy="-32" r="3" fill="{a}"/>
      <rect x="-36" y="-22" width="44" height="36" rx="10" fill="{bg}" stroke="{a}" stroke-width="2.2"/>
      <circle class="blink" cx="-22" cy="-6" r="3.5" fill="{a}"/><circle class="blink" cx="-6" cy="-6" r="3.5" fill="{a}"/>
      <path d="M-22 5 q8 5 16 0" fill="none" stroke="{a}" stroke-width="2" stroke-linecap="round"/>
      <rect x="14" y="-16" width="28" height="36" rx="4" fill="{bg}" stroke="{a}" stroke-width="2"/>
      <path d="M19 -8 h18 M19 -2 h12" stroke="{a}" stroke-width="1.5" stroke-linecap="round" stroke-opacity="0.6"/>
      <path class="check" d="M20 8 l5 5 l11 -12" fill="none" stroke="{a}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
      <path class="float" d="M-40 -30 l2 5 l5 2 l-5 2 l-2 5 l-2 -5 l-5 -2 l5 -2 z" fill="{a}"/>'''


def ill_aws(p):
    a, bg = p["accent"], p["surface1"]
    return f'''<path d="M-30 12 H18 A14 14 0 0 0 16 -16 A20 20 0 0 0 -22 -12 A13 13 0 0 0 -30 12 Z" fill="none" stroke="{a}" stroke-width="2.2" stroke-linejoin="round"/>
      <g class="float"><path d="M-6 6 V-10 M-12 -4 L-6 -10 L0 -4" fill="none" stroke="{a}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>
      <path d="M22 22 l-4 14 l6 -4 l6 4 l-4 -14" fill="{a}" fill-opacity="0.55"/>
      <circle cx="24" cy="18" r="11" fill="{a}"/>
      <path d="M19 18 l4 4 l7 -8" fill="none" stroke="{bg}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'''


def ill_pagobox(p):
    a, bg = p["accent"], p["surface1"]
    qr = "".join(f'<rect x="{-9 + (i % 3) * 7}" y="{-12 + (i // 3) * 7}" width="5" height="5" rx="1" fill="{a}" fill-opacity="{0.9 if i in (0, 2, 4, 6, 8) else 0.35}"/>' for i in range(9))
    return f'''<rect x="-15" y="-22" width="30" height="44" rx="6" fill="{bg}" stroke="{a}" stroke-width="2.2"/>
      {qr}
      <path d="M-5 15 h10" stroke="{a}" stroke-width="2" stroke-linecap="round"/>
      <path class="wave" d="M21 -8 a10 10 0 0 1 0 16" fill="none" stroke="{a}" stroke-width="2" stroke-linecap="round"/>
      <path class="wave w2" d="M27 -13 a16 16 0 0 1 0 26" fill="none" stroke="{a}" stroke-width="2" stroke-linecap="round"/>'''


def ill_chat(p):
    a, bg = p["accent"], p["surface1"]
    return f'''<path d="M-24 -16 h40 a8 8 0 0 1 8 8 v18 a8 8 0 0 1 -8 8 h-26 l-10 8 v-8 h-4 a8 8 0 0 1 -8 -8 v-18 a8 8 0 0 1 8 -8 z" fill="{bg}" stroke="{a}" stroke-width="2.2" stroke-linejoin="round"/>
      <circle class="dot" cx="-14" cy="1" r="3" fill="{a}"/><circle class="dot d2" cx="-4" cy="1" r="3" fill="{a}"/><circle class="dot d3" cx="6" cy="1" r="3" fill="{a}"/>'''


def glyph(kind, a):
    """Small 24px line icons for stack rows and the 'right now' card."""
    g = {
        "code": f'<path d="M-4 -7 L-11 0 L-4 7 M4 -7 L11 0 L4 7" fill="none" stroke="{a}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
        "server": f'<rect x="-10" y="-9" width="20" height="7" rx="2" fill="none" stroke="{a}" stroke-width="1.8"/><rect x="-10" y="2" width="20" height="7" rx="2" fill="none" stroke="{a}" stroke-width="1.8"/><circle cx="-6" cy="-5.5" r="1.2" fill="{a}"/><circle cx="-6" cy="5.5" r="1.2" fill="{a}"/>',
        "mobile": f'<rect x="-6.5" y="-10" width="13" height="20" rx="3" fill="none" stroke="{a}" stroke-width="1.8"/><path d="M-2 6.5 h4" stroke="{a}" stroke-width="1.8" stroke-linecap="round"/>',
        "desktop": f'<rect x="-10" y="-9" width="20" height="13" rx="2" fill="none" stroke="{a}" stroke-width="1.8"/><path d="M-4 9 h8 M0 4 v5" stroke="{a}" stroke-width="1.8" stroke-linecap="round"/>',
        "cloud": f'<path d="M-9 6 H7 A5 5 0 0 0 6 -4 A7 7 0 0 0 -7 -3 A4.5 4.5 0 0 0 -9 6 Z" fill="none" stroke="{a}" stroke-width="1.8" stroke-linejoin="round"/>',
        "people": f'<circle cx="-4" cy="-4" r="3.5" fill="none" stroke="{a}" stroke-width="1.8"/><circle cx="6" cy="-3" r="3" fill="none" stroke="{a}" stroke-width="1.8"/><path d="M-11 9 a7 7 0 0 1 14 0 M2 9 a5.5 5.5 0 0 1 10 -1" fill="none" stroke="{a}" stroke-width="1.8" stroke-linecap="round"/>',
        "cert": f'<circle cx="0" cy="-3" r="7" fill="none" stroke="{a}" stroke-width="1.8"/><path d="M-3 -3 l2 2 l4 -4" fill="none" stroke="{a}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><path d="M-4.5 3 L-6 11 L0 8 L6 11 L4.5 3" fill="none" stroke="{a}" stroke-width="1.8" stroke-linejoin="round"/>',
        "refresh": f'<g class="spin"><path d="M8 -4 A9 9 0 1 0 9 3" fill="none" stroke="{a}" stroke-width="1.9" stroke-linecap="round"/><path d="M9 -10 V-4 H3" fill="none" stroke="{a}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></g>',
        "travel": f'<path d="M-11 9 L-3 -4 L2 3 L5 -1 L11 9 Z" fill="none" stroke="{a}" stroke-width="1.8" stroke-linejoin="round"/><circle class="float" cx="6" cy="-8" r="2.6" fill="{a}"/>',
    }
    return g[kind]


ILLUSTRATIONS = {
    "card-aquarium": ill_aquarium, "card-etl": ill_etl,
    "card-agente": ill_agent, "card-aws": ill_aws,
}


# ---------------------------------------------------------------------------
# Copy (Spanish / English)
# ---------------------------------------------------------------------------

COPY = {
    "es": {
        "banner_label": "Jhordy Camacas, desarrollador de software en Ecuador",
        "eyebrow": "ECUADOR · FULL STACK DEVELOPER",
        "subtitle": "Pagos digitales · Chatbots · Desarrollo web · Cloud",
        "pill1": "Full Stack Developer en Solnus S.A.",
        "pill2": "AWS Student Builder · UTPL",
        "captions": ["Volcán Chimborazo", "Volcán Cotopaxi", "Centro histórico de Quito", "Laguna del Quilotoa"],
        "btn_mail": "Escríbeme",
        "btn_english": "Inglés B2",
        "btn_lang": "English",
        "lang_code": "EN",
        "role": "Full Stack Developer",
        "company": "Solnus S.A. · Ecuador · Soluciones de pagos y atención digital",
        "dates": "Jul 2026 – Presente",
        "focus": "EN QUÉ TRABAJO",
        "products": [
            ("PagoBox", "Plataforma de cobros digitales para comercios.", "Hoy la actualizo y le doy mantenimiento."),
            ("Chatbots de WhatsApp", "Atención y agendamiento automatizados", "para los clientes de la empresa."),
        ],
        "view": "Ver proyecto →",
        "now_title": "AHORA MISMO",
        "now": [
            ("cert", "AWS", "Certificaciones en curso"),
            ("refresh", "PagoBox", "Mantenimiento y mejoras"),
            ("people", "AWS Student Builder", "Logística en la UTPL"),
            ("travel", "Viajes", "Planeando el próximo viaje"),
        ],
        "stack_title": "STACK Y HABILIDADES",
        "stack": [
            ("Lenguajes", ["Python", "TypeScript", "JavaScript", "Java", "Scala"]),
            ("Backend", ["Django", "Django REST", "PostgreSQL", "MySQL"]),
            ("Frontend y móvil", ["React Native", "Expo", "Angular", "Ionic", "HTML", "CSS"]),
            ("Escritorio y datos", ["PySide6", "OCR", "Pandas", "NumPy", "Power BI"]),
            ("Cloud", ["AWS", "Docker", "Git", "GitHub"]),
            ("Habilidades blandas", ["Comunicación", "Facilidad de palabra", "Liderazgo", "Trabajo en equipo", "Logística"]),
        ],
        "cards": {
            "card-aquarium": ("CLIENTE · LOJA", "Exotic D. Aquarium", [
                "Sitio web que desarrollé y vendí",
                "a un acuario: catálogo, buscador",
                "y contacto por WhatsApp."], ["JavaScript", "HTML", "CSS"]),
            "card-etl": ("PROYECTO PERSONAL", "Pipeline ETL de streaming", [
                "Extracción, transformación y",
                "carga hacia una base de datos",
                "relacional, organizado por capas."], ["Scala 3", "JDBC", "MySQL"]),
            "card-agente": ("UNIVERSIDAD", "Agente IA para docentes", [
                "Asistente que genera y valida",
                "recursos didácticos para",
                "docentes universitarios."], ["IA generativa", "Agentes", "Educación"]),
            "card-aws": ("UTPL · LOGÍSTICA", "AWS Student Builder", [
                "Me encargo de la logística de",
                "la comunidad. En camino a mis",
                "certificaciones de AWS."], ["AWS", "Liderazgo", "Comunidad"]),
        },
    },
    "en": {
        "banner_label": "Jhordy Camacas, software developer in Ecuador",
        "eyebrow": "ECUADOR · FULL STACK DEVELOPER",
        "subtitle": "Digital payments · Chatbots · Web development · Cloud",
        "pill1": "Full Stack Developer at Solnus S.A.",
        "pill2": "AWS Student Builder · UTPL",
        "captions": ["Chimborazo Volcano", "Cotopaxi Volcano", "Historic center of Quito", "Quilotoa Crater Lake"],
        "btn_mail": "Email me",
        "btn_english": "English B2",
        "btn_lang": "Español",
        "lang_code": "ES",
        "role": "Full Stack Developer",
        "company": "Solnus S.A. · Ecuador · Payments and digital customer service",
        "dates": "Jul 2026 – Present",
        "focus": "WHAT I WORK ON",
        "products": [
            ("PagoBox", "Digital payment platform for merchants.", "I now maintain and keep it up to date."),
            ("WhatsApp chatbots", "Automated customer service and", "appointment booking for clients."),
        ],
        "view": "View project →",
        "now_title": "RIGHT NOW",
        "now": [
            ("cert", "AWS", "Certifications in progress"),
            ("refresh", "PagoBox", "Maintenance and updates"),
            ("people", "AWS Student Builder", "Logistics at UTPL"),
            ("travel", "Travel", "Planning the next trip"),
        ],
        "stack_title": "STACK AND SKILLS",
        "stack": [
            ("Languages", ["Python", "TypeScript", "JavaScript", "Java", "Scala"]),
            ("Backend", ["Django", "Django REST", "PostgreSQL", "MySQL"]),
            ("Frontend & mobile", ["React Native", "Expo", "Angular", "Ionic", "HTML", "CSS"]),
            ("Desktop & data", ["PySide6", "OCR", "Pandas", "NumPy", "Power BI"]),
            ("Cloud", ["AWS", "Docker", "Git", "GitHub"]),
            ("Soft skills", ["Communication", "Public speaking", "Leadership", "Teamwork", "Logistics"]),
        ],
        "cards": {
            "card-aquarium": ("CLIENT · LOJA", "Exotic D. Aquarium", [
                "Website I built and sold to an",
                "aquarium store: catalog, search",
                "and WhatsApp contact."], ["JavaScript", "HTML", "CSS"]),
            "card-etl": ("PERSONAL PROJECT", "Streaming ETL pipeline", [
                "Extraction, transformation and",
                "loading into a relational",
                "database, organized in layers."], ["Scala 3", "JDBC", "MySQL"]),
            "card-agente": ("UNIVERSITY", "AI agent for teachers", [
                "Assistant that generates and",
                "validates teaching materials",
                "for university faculty."], ["Generative AI", "Agents", "Education"]),
            "card-aws": ("UTPL · LOGISTICS", "AWS Student Builder", [
                "I run logistics for the student",
                "community while working toward",
                "my AWS certifications."], ["AWS", "Leadership", "Community"]),
        },
    },
}

LINKED_CARDS = {"card-aquarium", "card-etl"}

# ---------------------------------------------------------------------------
# Banner: Ecuador photos with crossfade + Ken Burns
# ---------------------------------------------------------------------------

BANNER_W, BANNER_H = 1280, 440
SLIDE_SECONDS = 7
SLIDES = ["chimborazo", "cotopaxi", "quito", "quilotoa"]


def photo_uri(name):
    data = base64.b64encode((PHOTOS / f"{name}.jpg").read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{data}"


def banner(p, c):
    n = len(SLIDES)
    cycle = n * SLIDE_SECONDS
    show = 100 / n
    slides = []
    for i, (name, caption) in enumerate(zip(SLIDES, c["captions"])):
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
    w1 = round(text_width(c["pill1"], 15) + 52)
    w2 = round(text_width(c["pill2"], 15) + 40)
    x2 = 72 + w1 + 12
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {BANNER_W} {BANNER_H}" width="{BANNER_W}" height="{BANNER_H}" role="img" aria-label="{escape(c["banner_label"])}">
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

    <rect x="72" y="118" width="36" height="2" fill="#7fa898"/>
    <text x="120" y="124" font-family="{SANS}" font-size="14" font-weight="600" letter-spacing="3.5" fill="#c3d4cc">{escape(c["eyebrow"])}</text>
    <text x="70" y="200" font-family="{SERIF}" font-size="72" font-weight="600" fill="#f4f8f6">Jhordy Camacas</text>
    <text x="72" y="248" font-family="{SANS}" font-size="22" fill="#d6e6df">{escape(c["subtitle"])}</text>
    <g font-family="{SANS}" font-size="15" font-weight="600" fill="#eef4f1">
      <rect x="72" y="282" width="{w1}" height="34" rx="17" fill="#ffffff" fill-opacity="0.08" stroke="#7fa898" stroke-opacity="0.6"/>
      <circle cx="92" cy="299" r="5" fill="#7fa898"/>
      <text x="106" y="304">{escape(c["pill1"])}</text>
      <rect x="{x2}" y="282" width="{w2}" height="34" rx="17" fill="#ffffff" fill-opacity="0.08" stroke="#ffffff" stroke-opacity="0.25"/>
      <text x="{x2 + 20}" y="304">{escape(c["pill2"])}</text>
    </g>

    <rect x="0" y="{BANNER_H - 4}" width="{BANNER_W}" height="4" fill="#ffffff" fill-opacity="0.12"/>
    <rect class="prog" x="0" y="{BANNER_H - 4}" width="{BANNER_W}" height="4" fill="url(#accent)"/>
  </g>
  <rect x="0.75" y="0.75" width="{BANNER_W - 1.5}" height="{BANNER_H - 1.5}" rx="20" fill="none" stroke="{p["frame"]}" stroke-width="1.5"/>
</svg>
"""


# ---------------------------------------------------------------------------
# Buttons
# ---------------------------------------------------------------------------

def icon_linkedin(p, c):
    return ('<rect x="14" y="10" width="20" height="20" rx="4" fill="#0A66C2"/>'
            '<text x="24" y="25" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="800" fill="#fff">in</text>')


def icon_mail(p, c):
    return (f'<rect x="14" y="12" width="20" height="16" rx="3" fill="none" stroke="{p["icon"]}" stroke-width="2"/>'
            f'<path d="M15 14l9 7 9-7" fill="none" stroke="{p["icon"]}" stroke-width="2" stroke-linejoin="round"/>')


def icon_globe(p, c):
    s = p["icon"]
    return (f'<circle cx="24" cy="20" r="9.5" fill="none" stroke="{s}" stroke-width="2"/>'
            f'<ellipse cx="24" cy="20" rx="4" ry="9.5" fill="none" stroke="{s}" stroke-width="1.6"/>'
            f'<path d="M14.5 20h19" stroke="{s}" stroke-width="1.6"/>')


def icon_lang(p, c):
    return (f'<rect x="12" y="10" width="26" height="20" rx="5" fill="{p["accent"]}"/>'
            f'<text x="25" y="24.5" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="800" fill="{p["surface1"]}">{c["lang_code"]}</text>')


BUTTONS = {
    "btn-linkedin": (lambda c: "LinkedIn", icon_linkedin),
    "btn-correo": (lambda c: c["btn_mail"], icon_mail),
    "btn-ingles": (lambda c: c["btn_english"], icon_globe),
    "btn-idioma": (lambda c: c["btn_lang"], icon_lang),
}


def button(p, c, label, icon):
    text = label(c)
    w = round(46 + text_width(text, 15) * 1.05 + 18)
    t = escape(text)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 40" width="{w}" height="40" role="img" aria-label="{t}">
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="38.5" rx="20" fill="{p["surface1"]}" stroke="{p["frame"]}" stroke-width="1.5"/>
  {icon(p, c)}
  <text x="46" y="25.5" font-family="{SANS}" font-size="15" font-weight="600" fill="{p["text"]}" letter-spacing="0.3">{t}</text>
</svg>
"""


# ---------------------------------------------------------------------------
# Experience card (Solnus S.A.)
# ---------------------------------------------------------------------------

EXP_W, EXP_H = 960, 300


def experience(p, c):
    tiles, x = [], 40
    tw = (EXP_W - 80 - 16) / 2
    for (name, l1, l2), ill in zip(c["products"], (ill_pagobox, ill_chat)):
        tiles.append(
            f'<rect x="{x:.1f}" y="150" width="{tw:.1f}" height="92" rx="12" fill="{p["tile"]}" stroke="{p["border"]}"/>'
            f'<rect x="{x + 20:.1f}" y="166" width="22" height="3" rx="1.5" fill="{p["accent"]}"/>'
            f'<text x="{x + 20:.1f}" y="193" font-size="18" font-weight="700" fill="{p["text"]}">{escape(name)}</text>'
            f'<text x="{x + 20:.1f}" y="215" font-size="14" fill="{p["muted"]}">{escape(l1)}</text>'
            f'<text x="{x + 20:.1f}" y="233" font-size="14" fill="{p["muted"]}">{escape(l2)}</text>'
            f'<circle cx="{x + tw - 56:.1f}" cy="196" r="34" fill="{p["chip_bg"]}"/>'
            f'<g transform="translate({x + tw - 56:.1f} 196)">{ill(p)}</g>'
        )
        x += tw + 16
    tiles_svg = "\n    ".join(tiles)
    chips = chips_row(p, ["Python", "Django REST", "React Native", "PySide6", "PostgreSQL", "WhatsApp API"], 40, 258, logos=True)
    dw = round(text_width(c["dates"], 14) + 52)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {EXP_W} {EXP_H}" width="{EXP_W}" height="{EXP_H}" role="img" aria-label="Solnus S.A., {escape(c["role"])}, {escape(c["dates"])}">
  <defs>
    {gradients(p)}
  </defs>
  <style>
    .live {{ animation: live 2.4s ease-in-out infinite; }}
    @keyframes live {{ 0%, 100% {{ opacity: 0.35; }} 50% {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .live {{ animation: none; }} }}
    {ANIM_CSS}
  </style>
  <rect x="0.75" y="0.75" width="{EXP_W - 1.5}" height="{EXP_H - 1.5}" rx="18" fill="url(#surface)" stroke="{p["frame"]}" stroke-width="1.5"/>
  <rect x="40" y="36" width="64" height="64" rx="16" fill="{p["chip_bg"]}" stroke="{p["border"]}"/>
  <text x="72" y="81" text-anchor="middle" font-family="{SERIF}" font-size="38" font-weight="700" fill="{p["accent"]}">S</text>
  <g font-family="{SANS}">
    <text x="124" y="62" font-size="24" font-weight="700" fill="{p["text"]}">{escape(c["role"])}</text>
    <text x="124" y="90" font-size="16" fill="{p["muted"]}">{escape(c["company"])}</text>
    <rect x="{EXP_W - 40 - dw}" y="44" width="{dw}" height="32" rx="16" fill="{p["chip_bg"]}" stroke="{p["border"]}"/>
    <circle class="live" cx="{EXP_W - 40 - dw + 20}" cy="60" r="5" fill="{p["accent"]}"/>
    <text x="{EXP_W - 40 - dw + 34}" y="65" font-size="14" font-weight="600" fill="{p["chip_text"]}">{escape(c["dates"])}</text>
    <text x="40" y="132" font-size="12" font-weight="700" letter-spacing="2.5" fill="{p["accent"]}">{escape(c["focus"])}</text>
    {tiles_svg}
  </g>
  <g font-family="{SANS}" font-size="12.5" font-weight="600" fill="{p["chip_text"]}">
    {chips}
  </g>
</svg>
"""


# ---------------------------------------------------------------------------
# Small cards (projects and roles)
# ---------------------------------------------------------------------------

CARD_W, CARD_H = 480, 230


def card(p, c, key):
    eyebrow, title, lines, chips = c["cards"][key]
    t = escape(title)
    desc = "\n".join(
        f'    <text x="28" y="{108 + i * 22}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    link = (f'<text x="{CARD_W - 28}" y="200" text-anchor="end" font-family="{SANS}" font-size="14" '
            f'font-weight="700" fill="{p["accent"]}">{escape(c["view"])}</text>') if key in LINKED_CARDS else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CARD_W} {CARD_H}" width="{CARD_W}" height="{CARD_H}" role="img" aria-label="{t}">
  <defs>
    {gradients(p)}
  </defs>
  <style>{ANIM_CSS}</style>
  <rect x="0.75" y="0.75" width="{CARD_W - 1.5}" height="{CARD_H - 1.5}" rx="16" fill="url(#surface)" stroke="{p["frame"]}" stroke-width="1.5"/>
  <circle cx="{CARD_W - 84}" cy="100" r="54" fill="{p["chip_bg"]}"/>
  <g transform="translate({CARD_W - 84} 100)">{ILLUSTRATIONS[key](p)}</g>
  <rect x="28" y="30" width="28" height="3" rx="1.5" fill="url(#accent)"/>
  <text x="66" y="35" font-family="{SANS}" font-size="11.5" font-weight="700" letter-spacing="2" fill="{p["accent"]}">{escape(eyebrow)}</text>
  <text x="28" y="72" font-family="{SANS}" font-size="22" font-weight="700" fill="{p["text"]}">{t}</text>
  <g font-family="{SANS}" font-size="15" fill="{p["muted"]}">
{desc}
  </g>
  <g font-family="{SANS}" font-size="12.5" font-weight="600" fill="{p["chip_text"]}">
    {chips_row(p, chips, 28, 182, logos=True)}
  </g>
  {link}
</svg>
"""


# ---------------------------------------------------------------------------
# Stack card: quiet text chips instead of colorful logos
# ---------------------------------------------------------------------------

STACK_W, STACK_ROW = 960, 46
STACK_GLYPHS = ["code", "server", "mobile", "desktop", "cloud", "people"]


def stack(p, c):
    rows = c["stack"]
    top = 34
    h = top + len(rows) * STACK_ROW + 14
    body = []
    for i, (label, items) in enumerate(rows):
        y = top + i * STACK_ROW
        if i:
            body.append(f'<rect x="40" y="{y - 10}" width="{STACK_W - 80}" height="1" fill="{p["border"]}"/>')
        body.append(f'<circle cx="54" cy="{y + 13}" r="15" fill="{p["chip_bg"]}"/>'
                    f'<g transform="translate(54 {y + 13})">{glyph(STACK_GLYPHS[i], p["accent"])}</g>')
        body.append(f'<text x="80" y="{y + 18}" font-size="14" font-weight="700" fill="{p["text"]}">{escape(label)}</text>')
        body.append(f'<g font-size="12.5" font-weight="600" fill="{p["chip_text"]}">{chips_row(p, items, 250, y, logos=True)}</g>')
    body_svg = "\n    ".join(body)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {STACK_W} {h}" width="{STACK_W}" height="{h}" role="img" aria-label="{escape(c["stack_title"].capitalize())}">
  <defs>
    {gradients(p)}
  </defs>
  <rect x="0.75" y="0.75" width="{STACK_W - 1.5}" height="{h - 1.5}" rx="18" fill="url(#surface)" stroke="{p["frame"]}" stroke-width="1.5"/>
  <g font-family="{SANS}">
    {body_svg}
  </g>
</svg>
"""


# ---------------------------------------------------------------------------
# "Right now" card
# ---------------------------------------------------------------------------

NOW_W, NOW_H = 960, 160


def now(p, c):
    tw = (NOW_W - 80 - 3 * 16) / 4
    tiles, x = [], 40
    for kind, l1, l2 in c["now"]:
        tiles.append(
            f'<rect x="{x:.1f}" y="20" width="{tw:.1f}" height="120" rx="14" fill="{p["tile"]}" stroke="{p["border"]}"/>'
            f'<circle cx="{x + 40:.1f}" cy="58" r="22" fill="{p["chip_bg"]}"/>'
            f'<g transform="translate({x + 40:.1f} 58) scale(1.15)">{glyph(kind, p["accent"])}</g>'
            f'<text x="{x + 20:.1f}" y="106" font-size="15" font-weight="700" fill="{p["text"]}">{escape(l1)}</text>'
            f'<text x="{x + 20:.1f}" y="126" font-size="13.5" fill="{p["muted"]}">{escape(l2)}</text>'
        )
        x += tw + 16
    tiles_svg = "\n    ".join(tiles)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {NOW_W} {NOW_H}" width="{NOW_W}" height="{NOW_H}" role="img" aria-label="{escape(c["now_title"].capitalize())}">
  <defs>
    {gradients(p)}
  </defs>
  <style>{ANIM_CSS}</style>
  <rect x="0.75" y="0.75" width="{NOW_W - 1.5}" height="{NOW_H - 1.5}" rx="18" fill="url(#surface)" stroke="{p["frame"]}" stroke-width="1.5"/>
  <g font-family="{SANS}">
    {tiles_svg}
  </g>
</svg>
"""


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def build():
    assets = {"banner": banner, "experiencia-solnus": experience, "stack": stack, "ahora": now}
    for name, (label, icon) in BUTTONS.items():
        assets[name] = lambda p, c, label=label, icon=icon: button(p, c, label, icon)
    for key in COPY["es"]["cards"]:
        assets[key] = lambda p, c, key=key: card(p, c, key)
    return assets


def main():
    ASSETS.mkdir(exist_ok=True)
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    count = 0
    for name, render in build().items():
        for lang in LANGS:
            for theme, palette in THEMES.items():
                out = ASSETS / f"{name}-{lang}-{theme}.svg"
                out.write_text(render(palette, COPY[lang]), encoding="utf-8", newline="\n")
                count += 1
    print(f"Generated {count} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
