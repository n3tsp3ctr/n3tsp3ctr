import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets")
os.makedirs(OUT_DIR, exist_ok=True)


def make_scallop_path(cx, cy, r_base, amp, lobes=12, steps=240):
    pts = []
    for i in range(steps):
        t = 2 * math.pi * i / steps
        r = r_base + amp * math.cos(lobes * t)
        pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts) + " Z"


def make_clover_path(cx, cy, r_base, amp, lobes=4, steps=180):
    pts = []
    for i in range(steps):
        t = 2 * math.pi * i / steps
        r = r_base + amp * math.cos(lobes * (t - math.pi / 4))
        pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts) + " Z"


def make_wave_path(x0, y0, width, amp=3.0, period=26.0, steps=90):
    pts = []
    for i in range(steps + 1):
        x = x0 + width * i / steps
        y = y0 + amp * math.sin(2 * math.pi * (x - x0) / period)
        pts.append((x, y))
    return "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts)


THEMES = {
    "dark": {
        "surface": "#16141C",
        "surface_tile": "#201D2A",
        "outline": "#383346",
        "on_surface": "#F2ECF9",
        "on_surface_var": "#BDB6C9",
        "primary": "#D0BCFF",
        "primary_hi": "#E6DAFF",
        "on_primary": "#381E72",
        "primary_container": "#3F2D6E",
        "primary_container_2": "#543D92",
        "on_primary_container": "#EADDFF",
        "secondary_bar": "#EFB8C8",
        "track": "#322D40",
        "accent_soft": "#2A233E",
    },
    "light": {
        "surface": "#F6F0FA",
        "surface_tile": "#EDE4F7",
        "outline": "#DDD4EA",
        "on_surface": "#1D1B22",
        "on_surface_var": "#534D5E",
        "primary": "#6750A4",
        "primary_hi": "#856BC8",
        "on_primary": "#FFFFFF",
        "primary_container": "#E6D9FF",
        "primary_container_2": "#D5C1FF",
        "on_primary_container": "#21005D",
        "secondary_bar": "#984061",
        "track": "#DDD2EE",
        "accent_soft": "#EAE0F8",
    },
}

FONT = "'Google Sans', 'Roboto', 'Segoe UI', system-ui, -apple-system, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', 'Fira Code', ui-monospace, monospace"


def build_header(mode):
    c = THEMES[mode]
    cookie = make_scallop_path(0, 0, 74, 8.8, lobes=12)
    clover = make_clover_path(0, 0, 34, 7.8, lobes=4)
    wave = make_wave_path(0, 0, 312, amp=3.1, period=26.0, steps=120)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="226" viewBox="0 0 900 226" fill="none">
  <defs>
    <clipPath id="card-clip">
      <rect x="2" y="2" width="896" height="222" rx="34"/>
    </clipPath>
    <clipPath id="wave-clip">
      <rect x="52" y="132" width="256" height="16"/>
    </clipPath>
    <radialGradient id="glow" cx="80%" cy="48%" r="50%">
      <stop offset="0%" stop-color="{c["primary"]}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{c["surface"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="cookie-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["primary_container_2"]}"/>
      <stop offset="100%" stop-color="{c["primary_container"]}"/>
    </linearGradient>
    <linearGradient id="clover-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{c["primary_hi"]}"/>
      <stop offset="100%" stop-color="{c["primary"]}"/>
    </linearGradient>
    <style>
      .name {{ font-family: {FONT}; font-size: 58px; font-weight: 800; letter-spacing: -2.3px; fill: {c["on_surface"]}; }}
      .sub {{ font-family: {FONT}; font-size: 16.5px; font-weight: 500; fill: {c["on_surface_var"]}; }}
      .badge {{ font-family: {FONT}; font-size: 11px; font-weight: 800; letter-spacing: 1px; fill: {c["on_primary_container"]}; }}
      .mono {{ font-family: {MONO}; font-size: 16px; font-weight: 800; fill: {c["on_primary_container"]}; }}
      @keyframes spinSlow {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes spinRev {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
      @keyframes slideW {{ from {{ transform: translateX(0px); }} to {{ transform: translateX(-26px); }} }}
      @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      .s1 {{ animation: spinSlow 46s linear infinite; }}
      .s2 {{ animation: spinRev 30s linear infinite; }}
      .w {{ animation: slideW 2.5s linear infinite; }}
      .p {{ animation: pulse 2.2s ease-in-out infinite; }}
    </style>
  </defs>

  <rect x="2" y="2" width="896" height="222" rx="34" fill="{c["surface"]}" stroke="{c["outline"]}" stroke-width="1.5"/>

  <g clip-path="url(#card-clip)">
    <rect x="2" y="2" width="896" height="222" fill="url(#glow)"/>

    <!-- Subtle tilted tonal capsule backdrop for architectural depth -->
    <rect x="598" y="34" width="230" height="62" rx="31" transform="rotate(-16 713 65)" fill="{c["accent_soft"]}" opacity="0.75"/>
    <rect x="650" y="148" width="180" height="44" rx="22" transform="rotate(-16 740 170)" fill="{c["accent_soft"]}" opacity="0.5"/>

    <!-- Dotted orbital accent ring -->
    <circle cx="754" cy="113" r="96" stroke="{c["primary"]}" stroke-opacity="0.16" stroke-width="1.5" stroke-dasharray="4 8"/>

    <!-- Rotating 12-scallop M3E Cookie with code pill -->
    <g transform="translate(754, 113)">
      <g class="s1">
        <path d="{cookie}" fill="url(#cookie-grad)"/>
      </g>
      <rect x="-32" y="-17" width="64" height="34" rx="17" fill="{c["surface"]}" opacity="0.82"/>
      <text x="0" y="5.5" text-anchor="middle" class="mono">&lt;/&gt;</text>
    </g>

    <!-- Overlapping counter-rotating 4-leaf Clover with sparkle -->
    <g transform="translate(670, 152)">
      <g class="s2">
        <path d="{clover}" fill="url(#clover-grad)"/>
      </g>
      <path d="M0 -9 L2.5 -2.5 L9 0 L2.5 2.5 L0 9 L-2.5 2.5 L-9 0 L-2.5 -2.5 Z" fill="{c["on_primary"]}"/>
    </g>

    <!-- Floating expressive micro-pill & ring -->
    <rect x="616" y="42" width="54" height="24" rx="12" fill="{c["primary_container"]}" stroke="{c["primary"]}" stroke-opacity="0.3" stroke-width="1.2"/>
    <circle cx="630" cy="54" r="4" fill="{c["primary"]}"/>
    <rect x="640" y="51" width="20" height="6" rx="3" fill="{c["on_primary_container"]}" opacity="0.7"/>

    <circle cx="834" cy="48" r="11" fill="{c["secondary_bar"]}" opacity="0.85"/>
  </g>

  <!-- Clean left editorial block -->
  <rect x="52" y="34" width="204" height="28" rx="14" fill="{c["primary_container"]}"/>
  <circle cx="69" cy="48" r="4" fill="{c["primary"]}" class="p"/>
  <text x="82" y="52" class="badge">MATERIAL 3 EXPRESSIVE</text>

  <text x="50" y="120" class="name">n3tsp3ctr</text>

  <g clip-path="url(#wave-clip)">
    <g transform="translate(52, 140)">
      <path class="w" d="{wave}" stroke="{c["primary"]}" stroke-width="3" stroke-linecap="round" fill="none"/>
    </g>
  </g>

  <text x="52" y="182" class="sub">Android-приложения &amp; моды для Minecraft</text>
</svg>
'''


def build_footer(mode, stats):
    c = THEMES[mode]
    stars = stats["stars"]
    commits = stats["commits"]
    cur_streak = stats["cur_streak"]
    best_streak = stats["best_streak"]
    langs = stats["top_langs"]  # e.g. [("Kotlin", 85.4), ("Java", 14.6)]

    # Bar math inside right tile (width 262)
    bar_w = 258
    l1_name, l1_pct = langs[0]
    l2_name, l2_pct = langs[1] if len(langs) > 1 else ("Other", 0.0)
    w1 = max(14, round(bar_w * l1_pct / 100.0) - 3)
    w2 = max(14, bar_w - w1 - 6)

    # Ring progress (circumference = 2 * pi * 32 = 201.06)
    r = 32
    circ = 2 * math.pi * r
    ratio = min(1.0, cur_streak / max(1, best_streak))
    dash = circ * max(0.25, ratio)
    gap = circ - dash

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="184" viewBox="0 0 900 184" fill="none">
  <defs>
    <clipPath id="footer-clip">
      <rect x="2" y="2" width="896" height="180" rx="34"/>
    </clipPath>
    <radialGradient id="fglow" cx="50%" cy="100%" r="65%">
      <stop offset="0%" stop-color="{c["primary"]}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{c["surface"]}" stop-opacity="0"/>
    </radialGradient>
    <style>
      .kicker {{ font-family: {FONT}; font-size: 10.5px; font-weight: 800; letter-spacing: 1px; fill: {c["primary"]}; }}
      .num {{ font-family: {FONT}; font-size: 28px; font-weight: 800; letter-spacing: -0.8px; fill: {c["on_surface"]}; }}
      .ring-num {{ font-family: {FONT}; font-size: 24px; font-weight: 800; fill: {c["on_surface"]}; }}
      .lbl {{ font-family: {FONT}; font-size: 12.5px; font-weight: 600; fill: {c["on_surface_var"]}; }}
      .sub {{ font-family: {FONT}; font-size: 12px; font-weight: 500; fill: {c["on_surface_var"]}; }}
      .lang {{ font-family: {FONT}; font-size: 13.5px; font-weight: 700; fill: {c["on_surface"]}; }}
      .pct {{ font-family: {MONO}; font-size: 12.5px; font-weight: 700; fill: {c["on_surface_var"]}; }}
    </style>
  </defs>

  <!-- Outer M3E Card (matches Header 1:1) -->
  <rect x="2" y="2" width="896" height="180" rx="34" fill="{c["surface"]}" stroke="{c["outline"]}" stroke-width="1.5"/>
  <g clip-path="url(#footer-clip)">
    <rect x="2" y="2" width="896" height="180" fill="url(#fglow)"/>
  </g>

  <!-- TILE 1: СТАТИСТИКА (Только звёзды и коммиты) -->
  <rect x="18" y="18" width="278" height="148" rx="24" fill="{c["surface_tile"]}"/>
  <text x="38" y="44" class="kicker">СТАТИСТИКА</text>

  <!-- Stars pill -->
  <g transform="translate(38, 58)">
    <rect x="0" y="0" width="114" height="88" rx="20" fill="{c["primary_container"]}" opacity="0.65"/>
    <!-- Star glyph -->
    <path d="M22 16 L24.2 20.8 L29.5 21.4 L25.5 25 L26.6 30.2 L22 27.6 L17.4 30.2 L18.5 25 L14.5 21.4 L19.8 20.8 Z" fill="{c["primary"]}"/>
    <text x="36" y="28" class="lbl">Звёзды</text>
    <text x="16" y="70" class="num">{stars}</text>
  </g>

  <!-- Commits pill -->
  <g transform="translate(162, 58)">
    <rect x="0" y="0" width="114" height="88" rx="20" fill="{c["primary_container"]}" opacity="0.65"/>
    <!-- Commit glyph -->
    <circle cx="21" cy="24" r="4.2" stroke="{c["primary"]}" stroke-width="2.2" fill="none"/>
    <line x1="12" y1="24" x2="16.8" y2="24" stroke="{c["primary"]}" stroke-width="2.2" stroke-linecap="round"/>
    <line x1="25.2" y1="24" x2="30" y2="24" stroke="{c["primary"]}" stroke-width="2.2" stroke-linecap="round"/>
    <text x="36" y="28" class="lbl">Коммиты</text>
    <text x="16" y="70" class="num">{commits}</text>
  </g>

  <!-- TILE 2: СЕРИЯ КОММИТОВ (Streak Ring) -->
  <rect x="310" y="18" width="260" height="148" rx="24" fill="{c["surface_tile"]}"/>
  <text x="440" y="44" text-anchor="middle" class="kicker">СЕРИЯ КОММИТОВ</text>

  <g transform="translate(440, 94)">
    <!-- Track ring -->
    <circle cx="0" cy="0" r="{r}" stroke="{c["track"]}" stroke-width="6.5" fill="none"/>
    <!-- Active M3E arc -->
    <circle cx="0" cy="0" r="{r}" stroke="{c["primary"]}" stroke-width="6.5" stroke-linecap="round" fill="none"
            stroke-dasharray="{dash:.1f} {gap:.1f}" transform="rotate(-90)"/>
    <!-- Flame dot at top -->
    <circle cx="0" cy="-{r}" r="5" fill="{c["secondary_bar"]}"/>
    <text x="0" y="8" text-anchor="middle" class="ring-num">{cur_streak}</text>
  </g>
  <text x="440" y="150" text-anchor="middle" class="sub">Рекорд: {best_streak} дн.</text>

  <!-- TILE 3: ТОП ЯЗЫКОВ -->
  <rect x="584" y="18" width="298" height="148" rx="24" fill="{c["surface_tile"]}"/>
  <text x="604" y="44" class="kicker">ТОП ЯЗЫКОВ</text>

  <!-- Expressive Segmented Progress Bar -->
  <g transform="translate(604, 66)">
    <rect x="0" y="0" width="{w1}" height="16" rx="8" fill="{c["primary"]}"/>
    <rect x="{w1 + 6}" y="0" width="{w2}" height="16" rx="8" fill="{c["secondary_bar"]}"/>
  </g>

  <!-- Language legend pills -->
  <g transform="translate(604, 102)">
    <rect x="0" y="0" width="124" height="44" rx="16" fill="{c["primary_container"]}" opacity="0.55"/>
    <circle cx="16" cy="22" r="5" fill="{c["primary"]}"/>
    <text x="29" y="20" class="lang">{l1_name}</text>
    <text x="29" y="36" class="pct">{l1_pct:.1f}%</text>

    <rect x="134" y="0" width="124" height="44" rx="16" fill="{c["primary_container"]}" opacity="0.4"/>
    <circle cx="150" cy="22" r="5" fill="{c["secondary_bar"]}"/>
    <text x="163" y="20" class="lang">{l2_name}</text>
    <text x="163" y="36" class="pct">{l2_pct:.1f}%</text>
  </g>
</svg>
'''


def main():
    stats = {
        "stars": 2,
        "commits": 24,
        "cur_streak": 2,
        "best_streak": 2,
        "top_langs": [("Kotlin", 85.4), ("Java", 14.6)],
    }
    for mode in ("dark", "light"):
        with open(os.path.join(OUT_DIR, f"header-m3-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(build_header(mode))
        with open(os.path.join(OUT_DIR, f"footer-{mode}.svg"), "w", encoding="utf-8") as f:
            f.write(build_footer(mode, stats))
    print("Generated header & footer SVGs (dark + light)")


if __name__ == "__main__":
    main()
