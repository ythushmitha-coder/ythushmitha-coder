#!/usr/bin/env python3
"""Generate cohesive animated dark & light SVG assets for Yasiru Thushmitha's GitHub profile."""

from pathlib import Path
from xml.sax.saxutils import escape

from sri_lanka_path import SRI_LANKA_PATHS

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

THEMES = {
    "dark": {
        "bg0": "#06080f",
        "bg1": "#0c1222",
        "bg2": "#111936",
        "panel": "#0d1526",
        "panel_alt": "#111c33",
        "panel_soft": "#0f172a",
        "border": "#1e293b",
        "border_glow": "#38bdf8",
        "grid": "#1e293b",
        "grid_op": "0.55",
        "text": "#f8fafc",
        "text_sub": "#cbd5e1",
        "muted": "#94a3b8",
        "dim": "#64748b",
        "cyan": "#00f5ff",
        "sky": "#38bdf8",
        "indigo": "#818cf8",
        "violet": "#7c3aed",
        "emerald": "#34d399",
        "amber": "#fbbf24",
        "cobalt": "#0044C2",
        "pill_bg": "#064e3b",
        "pill_text": "#34d399",
        "cyan_pill_bg": "#083344",
        "violet_pill_bg": "#2e1065",
        "shadow_op": "0.35",
        "code_kw": "#c084fc",
        "code_fn": "#38bdf8",
        "code_str": "#34d399",
        "code_key": "#fbbf24",
        "code_cm": "#64748b",
        "orb_op": "0.24",
    },
    "light": {
        "bg0": "#f8fafc",
        "bg1": "#f1f5f9",
        "bg2": "#e2e8f0",
        "panel": "#ffffff",
        "panel_alt": "#f1f5f9",
        "panel_soft": "#f8fafc",
        "border": "#cbd5e1",
        "border_glow": "#0284c7",
        "grid": "#cbd5e1",
        "grid_op": "0.55",
        "text": "#0f172a",
        "text_sub": "#334155",
        "muted": "#475569",
        "dim": "#64748b",
        "cyan": "#0284c7",
        "sky": "#0284c7",
        "indigo": "#4f46e5",
        "violet": "#7c3aed",
        "emerald": "#059669",
        "amber": "#d97706",
        "cobalt": "#0044C2",
        "pill_bg": "#d1fae5",
        "pill_text": "#047857",
        "cyan_pill_bg": "#e0f2fe",
        "violet_pill_bg": "#ede9fe",
        "shadow_op": "0.08",
        "code_kw": "#7c3aed",
        "code_fn": "#0284c7",
        "code_str": "#059669",
        "code_key": "#b45309",
        "code_cm": "#64748b",
        "orb_op": "0.14",
    },
}

# YasiruIND sleek geometric Y logo (from yasiruind.space/logo/yasiruindfav.svg)
Y_PATH = "M 130 100 L 250 240 L 370 100 L 285 270 L 260 440 L 240 440 L 215 270 Z"


def write_svg(rel_path: str, content: str) -> None:
    path = ASSETS / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")


def build_hero(theme: str) -> str:
    t = THEMES[theme]
    border_col = "#1e293b" if theme == "dark" else "#cbd5e1"
    term_bg = "#0a0f1d" if theme == "dark" else "#f1f5f9"
    logo_fill = "url(#logo-grad)"
    lk_fill_op = "0.28" if theme == "dark" else "0.14"
    lk_dots_col = t["cyan"] if theme == "dark" else t["indigo"]
    lk_dots_op = "0.38" if theme == "dark" else "0.24"
    lk_glow_op = "0.28" if theme == "dark" else "0.12"
    lk_paths_fill = "\n        ".join(f'<path d="{d}"/>' for d in SRI_LANKA_PATHS)
    lk_paths_outline = "\n        ".join(f'<path d="{d}"/>' for d in SRI_LANKA_PATHS[:1])
    lk_paths_clip = "\n        ".join(f'<path d="{d}"/>' for d in SRI_LANKA_PATHS)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 250" width="1000" height="250" role="img" aria-label="Yasiru Thushmitha — Web &amp; Software Developer · Cybersecurity Researcher · Sri Lanka">
  <defs>
    <linearGradient id="bg-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg0']}"/>
      <stop offset="52%" stop-color="{t['bg1']}"/>
      <stop offset="100%" stop-color="{t['bg2']}"/>
    </linearGradient>
    <linearGradient id="accent-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="50%" stop-color="{t['indigo']}"/>
      <stop offset="100%" stop-color="{t['emerald']}"/>
    </linearGradient>
    <linearGradient id="logo-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="55%" stop-color="{t['cobalt']}"/>
      <stop offset="100%" stop-color="{t['violet']}"/>
    </linearGradient>
    <linearGradient id="lk-fill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{lk_fill_op}"/>
      <stop offset="52%" stop-color="{t['cobalt']}" stop-opacity="{lk_fill_op}"/>
      <stop offset="100%" stop-color="{t['violet']}" stop-opacity="{lk_fill_op}"/>
    </linearGradient>
    <linearGradient id="lk-stroke" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['emerald']}"/>
      <stop offset="48%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['indigo']}"/>
    </linearGradient>
    <linearGradient id="scan-grad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['cyan']}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="{t['indigo']}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="orb-1" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{t['orb_op']}"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orb-2" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['indigo']}" stop-opacity="{lk_glow_op}"/>
      <stop offset="60%" stop-color="{t['violet']}" stop-opacity="0.1"/>
      <stop offset="100%" stop-color="{t['violet']}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t['grid']}" stroke-width="0.75"/>
    </pattern>
    <pattern id="lk-dots" width="8" height="8" patternUnits="userSpaceOnUse">
      <circle cx="4" cy="4" r="1.15" fill="{lk_dots_col}" opacity="{lk_dots_op}"/>
    </pattern>
    <clipPath id="card-clip">
      <rect x="0" y="0" width="1000" height="250" rx="18"/>
    </clipPath>
    <clipPath id="lk-clip">
      <g transform="translate(825, 126) scale(0.0205, -0.0205) translate(-5115, -5120)">
        {lk_paths_clip}
      </g>
    </clipPath>
  </defs>

  <style>
    .title {{
      font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
      font-weight: 800;
      font-size: 38px;
      fill: {t['text']};
      letter-spacing: 0.4px;
    }}
    .handle {{
      font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
      font-size: 12.5px;
      fill: {t['muted']};
    }}
    .badge-text {{
      font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
      font-size: 10.5px;
      font-weight: 700;
      fill: {t['pill_text']};
      letter-spacing: 1px;
    }}
    .brand-text {{
      font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
      font-size: 10.5px;
      font-weight: 700;
      fill: {t['text_sub']};
      letter-spacing: 0.7px;
    }}
    .role-text {{
      font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
      font-size: 14px;
      fill: {t['text_sub']};
      opacity: 0;
    }}
    .coord-text {{
      font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
      font-size: 9.5px;
      font-weight: 600;
      fill: {t['muted']};
      letter-spacing: 0.6px;
    }}

    /* INTRO REVEALS (no transform collision with SVG translate attributes) */
    .lk-reveal {{
      opacity: 0;
      animation: lkIn 0.85s ease-out 0.15s forwards;
    }}
    @keyframes lkIn {{
      0%   {{ opacity: 0; }}
      100% {{ opacity: 1; }}
    }}
    .title-reveal {{
      opacity: 0;
      animation: slideUp 0.7s cubic-bezier(0.22, 1, 0.36, 1) 0.1s forwards;
    }}
    .accent-reveal {{
      opacity: 0;
      transform-origin: 42px 120px;
      animation: barGrow 0.65s cubic-bezier(0.22, 1, 0.36, 1) 0.35s forwards;
    }}
    @keyframes barGrow {{
      0%   {{ opacity: 0; transform: scaleX(0); }}
      100% {{ opacity: 1; transform: scaleX(1); }}
    }}
    .left-pill   {{ opacity: 0; animation: slideUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) 0.2s forwards; }}
    .left-term   {{ opacity: 0; animation: slideUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) 0.45s forwards; }}
    .left-handle {{ opacity: 0; animation: slideUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) 0.6s forwards; }}

    @keyframes slideUp {{
      0%   {{ opacity: 0; transform: translateY(10px); }}
      100% {{ opacity: 1; transform: translateY(0px); }}
    }}

    /* CONTINUOUS AMBIENT MOTION */
    .r1 {{ animation: cycle 12s infinite 0.7s; }}
    .r2 {{ animation: cycle 12s infinite 3.7s; }}
    .r3 {{ animation: cycle 12s infinite 6.7s; }}
    .r4 {{ animation: cycle 12s infinite 9.7s; }}
    @keyframes cycle {{
      0%   {{ opacity: 0; transform: translateY(5px); }}
      5%   {{ opacity: 1; transform: translateY(0px); }}
      20%  {{ opacity: 1; transform: translateY(0px); }}
      25%  {{ opacity: 0; transform: translateY(-5px); }}
      100% {{ opacity: 0; }}
    }}
    .cursor {{ animation: blink 1s step-end infinite; }}
    @keyframes blink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0; }}
    }}
    .pulse-ring {{
      animation: pulse 2.2s ease-out infinite;
    }}
    @keyframes pulse {{
      0%   {{ transform: scale(1); opacity: 0.85; }}
      100% {{ transform: scale(2.9); opacity: 0; }}
    }}
    .scan {{
      animation: scanMove 5.8s linear infinite;
    }}
    @keyframes scanMove {{
      0%   {{ transform: translateX(-1000px); }}
      100% {{ transform: translateX(1000px); }}
    }}
    .float-a {{ animation: floatY 4.4s ease-in-out infinite; }}
    .float-b {{ animation: floatY 5.2s ease-in-out infinite 1.1s; }}
    @keyframes floatY {{
      0%, 100% {{ transform: translateY(0px); }}
      50%      {{ transform: translateY(-4px); }}
    }}
  </style>

  <g clip-path="url(#card-clip)">
    <!-- Backdrop -->
    <rect width="1000" height="250" fill="url(#bg-grad)"/>
    <rect width="1000" height="250" fill="url(#grid)" opacity="{t['grid_op']}"/>

    <!-- Ambient Orbs -->
    <circle cx="170" cy="48" r="200" fill="url(#orb-1)"/>
    <circle cx="825" cy="126" r="195" fill="url(#orb-2)"/>

    <!-- Top glowing border sweep -->
    <rect x="0" y="0" width="1000" height="3" fill="url(#accent-grad)" opacity="0.4"/>
    <rect x="0" y="0" width="320" height="3" fill="url(#scan-grad)" class="scan"/>

    <!-- LEFT COLUMN: Status Pill + YasiruIND Y Brand Chip -->
    <g class="left-pill">
      <rect x="42" y="32" width="222" height="26" rx="13" fill="{t['pill_bg']}" stroke="{t['emerald']}" stroke-opacity="0.45" stroke-width="1"/>
      <g transform="translate(56, 45)">
        <circle r="4" fill="{t['emerald']}" opacity="0.5" class="pulse-ring"/>
        <circle r="3.6" fill="{t['emerald']}"/>
      </g>
      <text x="69" y="49" class="badge-text">OPEN TO BUILD &amp; SECURE</text>

      <!-- Compact YasiruIND Y Brand Emblem Chip -->
      <rect x="274" y="32" width="104" height="26" rx="13" fill="{t['panel']}" stroke="{border_col}" stroke-width="1"/>
      <g transform="translate(282, 35) scale(0.038)">
        <path d="{Y_PATH}" fill="{logo_fill}" stroke="{t['cobalt']}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>
      </g>
      <text x="303" y="49" class="brand-text">YasiruIND</text>
    </g>

    <!-- Title -->
    <g class="title-reveal">
      <text x="42" y="106" class="title">Yasiru Thushmitha</text>
    </g>

    <!-- Accent bar -->
    <g class="accent-reveal">
      <rect x="42" y="119" width="128" height="3.5" rx="1.75" fill="url(#accent-grad)"/>
      <circle cx="178" cy="120.75" r="2.6" fill="{t['emerald']}"/>
    </g>

    <!-- Cycling Terminal Role Strip -->
    <g class="left-term">
      <rect x="42" y="138" width="520" height="42" rx="10" fill="{term_bg}" stroke="{border_col}" stroke-width="1"/>
      <text x="58" y="164" font-family="'JetBrains Mono', Consolas, monospace" font-size="14" font-weight="700" fill="{t['cyan']}">&gt;_</text>
      <text x="84" y="164" class="role-text r1">Web &amp; Software Developer</text>
      <text x="84" y="164" class="role-text r2">Cybersecurity Researcher</text>
      <text x="84" y="164" class="role-text r3">Systems Tooling in Rust &amp; Node.js</text>
      <text x="84" y="164" class="role-text r4">Clean Code · Strong Security</text>
      <rect x="536" y="150" width="8" height="17" rx="1.5" fill="{t['cyan']}" class="cursor"/>
    </g>

    <!-- Bottom Handle / Location Strip -->
    <g class="left-handle">
      <text x="42" y="210" class="handle">@ythushmitha-coder  ·  yasiruind.space  ·  Sri Lanka</text>
    </g>

    <!-- RIGHT COLUMN: Cyber Sri Lanka Vector Map (outer translate isolated from CSS transform!) -->
    <g transform="translate(825, 126)">
      <g class="lk-reveal">
        <!-- Subtle Sonar Crosshairs -->
        <line x1="-156" y1="0" x2="156" y2="0" stroke="{t['border']}" stroke-width="0.9" stroke-dasharray="4 6" opacity="0.55"/>
        <line x1="0" y1="-114" x2="0" y2="114" stroke="{t['border']}" stroke-width="0.9" stroke-dasharray="4 6" opacity="0.45"/>

        <!-- Rotating Radar Framing Rings -->
        <circle r="110" fill="none" stroke="{t['cyan']}" stroke-width="1" stroke-dasharray="5 9" opacity="0.32">
          <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="28s" repeatCount="indefinite"/>
        </circle>
        <circle r="92" fill="none" stroke="{t['indigo']}" stroke-width="1.15" stroke-dasharray="28 16 8 16" opacity="0.42">
          <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="18s" repeatCount="indefinite"/>
        </circle>
        <g>
          <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="13s" repeatCount="indefinite"/>
          <circle cx="110" cy="0" r="3.4" fill="{t['cyan']}" opacity="0.85"/>
          <circle cx="-110" cy="0" r="2.6" fill="{t['emerald']}" opacity="0.8"/>
        </g>

        <!-- Circuit Connector Lines Framing the Island -->
        <g stroke="{t['border']}" stroke-width="1.1" fill="none" opacity="0.85">
          <path d="M -185 88 L -132 88 L -112 68 L -88 68"/>
          <circle cx="-185" cy="88" r="2.5" fill="{t['cyan']}" stroke="none"/>
          <path d="M 88 -54 L 118 -54 L 136 -36 L 168 -36"/>
          <circle cx="168" cy="-36" r="2.5" fill="{t['indigo']}" stroke="none"/>
        </g>
      </g>
    </g>

    <!-- Actual Sri Lanka Island Vector Layers -->
    <g class="lk-reveal">
      <!-- Soft Translucent Island Fill -->
      <g transform="translate(825, 126) scale(0.0205, -0.0205) translate(-5115, -5120)" fill="url(#lk-fill)">
        {lk_paths_fill}
      </g>

      <!-- Cyber Dot-Grid Clipped Inside Sri Lanka -->
      <rect x="750" y="12" width="150" height="226" fill="url(#lk-dots)" clip-path="url(#lk-clip)"/>

      <!-- Glowing Gradient Coastline Outline -->
      <g transform="translate(825, 126) scale(0.0205, -0.0205) translate(-5115, -5120)" fill="none" stroke="url(#lk-stroke)" stroke-width="105" stroke-linejoin="round" stroke-linecap="round">
        {lk_paths_outline}
      </g>

      <!-- Subtle Animated Coastline Signal Pulse -->
      <g transform="translate(825, 126) scale(0.0205, -0.0205) translate(-5115, -5120)" fill="none" stroke="{t['cyan']}" stroke-width="135" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="2800 18000" opacity="0.85">
        <animate attributeName="stroke-dashoffset" from="20800" to="0" dur="6.5s" repeatCount="indefinite"/>
        {lk_paths_outline}
      </g>

      <!-- Network Nodes: Jaffna -> Kandy -> Colombo -->
      <g fill="none" stroke="{t['cyan']}" stroke-width="1.1" stroke-dasharray="3 4" opacity="0.65">
        <path d="M 797 36 L 810 154 L 777 177"/>
      </g>

      <!-- Jaffna Node -->
      <circle cx="797" cy="36" r="2.8" fill="{t['indigo']}"/>
      <!-- Kandy Node -->
      <circle cx="810" cy="154" r="3" fill="{t['cyan']}">
        <animate attributeName="opacity" values="1;0.4;1" dur="2.6s" repeatCount="indefinite"/>
      </circle>

      <!-- Colombo Primary Pulsing Location Beacon -->
      <g transform="translate(777, 177)">
        <circle r="4.5" fill="{t['emerald']}" opacity="0.6" class="pulse-ring"/>
        <circle r="4" fill="{t['emerald']}" stroke="{t['bg0']}" stroke-width="1.5"/>
      </g>

      <!-- Floating Island Metadata Chips -->
      <g class="float-a">
        <rect x="650" y="164" width="114" height="24" rx="12" fill="{t['panel']}" stroke="{t['emerald']}" stroke-opacity="0.55" stroke-width="1"/>
        <circle cx="664" cy="176" r="3" fill="{t['emerald']}"/>
        <text x="673" y="179.5" class="coord-text" fill="{t['text_sub']}">LK · COLOMBO</text>
      </g>

      <g class="float-b">
        <rect x="896" y="42" width="66" height="20" rx="10" fill="{t['cyan_pill_bg']}" stroke="{t['cyan']}" stroke-opacity="0.5" stroke-width="0.9"/>
        <text x="929" y="55.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9" font-weight="700" fill="{t['cyan']}">6.93°N</text>
      </g>

      <g class="float-a">
        <rect x="896" y="190" width="68" height="20" rx="10" fill="{t['violet_pill_bg']}" stroke="{t['indigo']}" stroke-opacity="0.5" stroke-width="0.9"/>
        <text x="930" y="203.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9" font-weight="700" fill="{t['indigo']}">79.85°E</text>
      </g>
    </g>

    <!-- Bottom glowing scanline -->
    <rect x="0" y="247" width="1000" height="3" fill="url(#accent-grad)" opacity="0.35"/>
    <rect x="0" y="247" width="280" height="3" fill="url(#scan-grad)" class="scan"/>

    <!-- Card Outer Border -->
    <rect x="0.75" y="0.75" width="998.5" height="248.5" rx="17.25" fill="none" stroke="{border_col}" stroke-width="1.5"/>
  </g>
</svg>"""


def build_badge(label: str, color: str, icon_path: str, width: float = 88.0) -> str:
    left_w = 22.0
    right_w = width - left_w
    text_x = left_w + right_w / 2 + 2.0
    total_w = width + 6.0
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total_w:.1f} 20" width="{total_w:.1f}" height="20" role="img" aria-label="{escape(label)}">
  <linearGradient id="b" x2="0" y2="100%">
    <stop offset="0" stop-color="#bbb" stop-opacity=".1"/>
    <stop offset="1" stop-opacity=".1"/>
  </linearGradient>
  <clipPath id="a">
    <rect x="3" width="{width:.1f}" height="20" rx="3" fill="#fff"/>
  </clipPath>
  <g clip-path="url(#a)">
    <rect x="3" width="{left_w:.1f}" height="20" fill="#1e293b"/>
    <rect x="{3 + left_w:.1f}" width="{right_w:.1f}" height="20" fill="{color}"/>
    <rect x="3" width="{width:.1f}" height="20" fill="url(#b)"/>
  </g>
  <g transform="translate(8, 4) scale(0.5)" fill="#fff">
    {icon_path}
  </g>
  <g fill="#fff" text-anchor="middle" font-family="DejaVu Sans,Verdana,Geneva,sans-serif" font-size="10.5" font-weight="600">
    <text x="{text_x:.1f}" y="14.8" fill="#010101" fill-opacity=".3">{escape(label)}</text>
    <text x="{text_x:.1f}" y="13.8">{escape(label)}</text>
  </g>
</svg>"""


def build_header(num: str, title: str, right_tag: str, theme: str, dur: str = "4.2s") -> str:
    t = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 36" width="1000" height="36" role="img" aria-label="{escape(num + ' ' + title)}">
  <defs>
    <linearGradient id="accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="55%" stop-color="{t['indigo']}"/>
      <stop offset="100%" stop-color="{t['emerald']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="pulse" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['emerald']}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{t['indigo']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <text x="2" y="22" font-family="'Segoe UI', -apple-system, Roboto, sans-serif" font-size="16.5" font-weight="800" fill="{t['cyan']}">{escape(num)}</text>
  <text x="26" y="22" font-family="'Segoe UI', -apple-system, Roboto, sans-serif" font-size="16.5" font-weight="800" fill="{t['text']}" letter-spacing="0.9">{escape(title)}</text>
  <text x="998" y="21" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="600" fill="{t['dim']}" letter-spacing="0.9">{escape(right_tag)}</text>
  <line x1="2" y1="32" x2="998" y2="32" stroke="{t['border']}" stroke-width="1.5"/>
  <rect x="2" y="31" width="235" height="2.4" rx="1.2" fill="url(#accent)"/>
  <rect x="-130" y="30.8" width="130" height="2.8" rx="1.4" fill="url(#pulse)">
    <animate attributeName="x" from="-130" to="1000" dur="{dur}" repeatCount="indefinite"/>
  </rect>
</svg>"""


def build_projects_showcase(theme: str) -> str:
    t = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 184" width="680" height="184" role="img" aria-label="Featured Builds and Security-Aware Tooling">
  <defs>
    <linearGradient id="pg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['panel']}"/>
      <stop offset="100%" stop-color="{t['panel_alt']}"/>
    </linearGradient>
    <linearGradient id="lineG" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="60%" stop-color="{t['indigo']}"/>
      <stop offset="100%" stop-color="{t['emerald']}"/>
    </linearGradient>
  </defs>
  <style>
    .eyebrow {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: {t['cyan']}; letter-spacing: 1.2px; }}
    .h1 {{ font-family: 'Segoe UI', -apple-system, Roboto, sans-serif; font-size: 22px; font-weight: 800; fill: {t['text']}; }}
    .body {{ font-family: 'Segoe UI', -apple-system, Roboto, sans-serif; font-size: 12.5px; fill: {t['muted']}; }}
    .chip {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10px; font-weight: 700; fill: {t['text_sub']}; }}
    .stat-k {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9px; fill: {t['dim']}; letter-spacing: 0.7px; }}
    .stat-v {{ font-family: 'Segoe UI', -apple-system, Roboto, sans-serif; font-size: 13px; font-weight: 700; fill: {t['text']}; }}
  </style>
  <rect x="1" y="1" width="678" height="182" rx="16" fill="url(#pg)" stroke="{t['border']}" stroke-width="1.4"/>
  <rect x="24" y="1" width="150" height="3.2" rx="1.6" fill="url(#lineG)"/>

  <!-- Live pill -->
  <rect x="546" y="20" width="110" height="22" rx="11" fill="{t['pill_bg']}" stroke="{t['emerald']}" stroke-opacity="0.45" stroke-width="0.9"/>
  <circle cx="561" cy="31" r="3.4" fill="{t['emerald']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="572" y="34.5" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{t['pill_text']}">SHIPPING 2026</text>

  <text x="26" y="34" class="eyebrow">SELECTED ENGINEERING WORK</text>
  <text x="26" y="66" class="h1">Production Web Apps &amp; Security Tooling</text>
  <text x="26" y="90" class="body">Desktop utilities written in Rust, privacy-first cleaners, and full-stack web experiences</text>
  <text x="26" y="108" class="body">built with clean architecture, minimal bloat, and security-first engineering.</text>

  <!-- Mini Highlight Tiles -->
  <rect x="26" y="126" width="148" height="40" rx="10" fill="{t['panel_soft']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="40" y="142" class="stat-k">PRIMARY</text>
  <text x="40" y="158" class="stat-v" fill="{t['cyan']}">Rust &amp; TypeScript</text>

  <rect x="184" y="126" width="148" height="40" rx="10" fill="{t['panel_soft']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="198" y="142" class="stat-k">FOCUS</text>
  <text x="198" y="158" class="stat-v">Secure Systems</text>

  <rect x="342" y="126" width="148" height="40" rx="10" fill="{t['panel_soft']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="356" y="142" class="stat-k">PLATFORM</text>
  <text x="356" y="158" class="stat-v">Web &amp; Windows</text>

  <rect x="500" y="126" width="156" height="40" rx="10" fill="{t['panel_soft']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="514" y="142" class="stat-k">PHILOSOPHY</text>
  <text x="514" y="158" class="stat-v">Zero Bloat · Fast</text>
</svg>"""


def build_security_illustration(theme: str) -> str:
    t = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 184" width="280" height="184" role="img" aria-label="Security Shield Radar Illustration">
  <defs>
    <radialGradient id="sg" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="shieldF" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="55%" stop-color="{t['indigo']}"/>
      <stop offset="100%" stop-color="{t['violet']}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="278" height="182" rx="16" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.4"/>
  <circle cx="140" cy="88" r="76" fill="url(#sg)"/>

  <!-- Concentric Radar Rings -->
  <g transform="translate(140, 88)">
    <circle r="64" fill="none" stroke="{t['border']}" stroke-width="1" stroke-dasharray="4 6"/>
    <circle r="48" fill="none" stroke="{t['indigo']}" stroke-width="1.1" opacity="0.45">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="16s" repeatCount="indefinite"/>
    </circle>
    <g>
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="9s" repeatCount="indefinite"/>
      <path d="M 0 -64 A 64 64 0 0 1 55.4 -32" fill="none" stroke="{t['cyan']}" stroke-width="2.4" stroke-linecap="round"/>
      <circle cx="55.4" cy="-32" r="3.5" fill="{t['cyan']}"/>
    </g>

    <!-- Pulse Ring -->
    <circle r="24" fill="none" stroke="{t['emerald']}" stroke-width="1.5" opacity="0.7">
      <animate attributeName="r" values="24;62" dur="2.8s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.7;0" dur="2.8s" repeatCount="indefinite"/>
    </circle>

    <!-- Shield Icon -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0;0 -3.5;0 0" dur="3.6s" repeatCount="indefinite"/>
      <path d="M 0 -29 L 23 -19 L 23 1 C 23 15 12 24 0 30 C -12 24 -23 15 -23 1 L -23 -19 Z" fill="{t['panel_alt']}" stroke="url(#shieldF)" stroke-width="2.8" stroke-linejoin="round"/>
      <path d="M -8 1 L -2 7 L 10 -6" fill="none" stroke="{t['emerald']}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
  </g>

  <text x="140" y="166" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" font-weight="700" fill="{t['emerald']}" letter-spacing="1">SECURITY · VERIFIED</text>
</svg>"""


def build_project_card(
    theme: str,
    tag: str,
    title: str,
    desc: str,
    pill: str,
    accent_hex: str,
    bg_dark: str,
    border_dark: str,
    icon_bg: str,
    icon_svg: str,
    pill_color: str,
    pill_bg_dark: str,
) -> str:
    t = THEMES[theme]
    card_bg = bg_dark if theme == "dark" else "#ffffff"
    card_border = border_dark if theme == "dark" else "#cbd5e1"
    p_bg = pill_bg_dark if theme == "dark" else "#e0f2fe"
    p_fg = pill_color if theme == "dark" else "#0369a1"
    if pill == "LIVE":
        p_bg = "#064e3b" if theme == "dark" else "#d1fae5"
        p_fg = "#34d399" if theme == "dark" else "#047857"
    elif pill == "RUST":
        p_bg = "#431407" if theme == "dark" else "#ffedd5"
        p_fg = "#fb923c" if theme == "dark" else "#c2410c"
    elif pill == "SEC":
        p_bg = "#2e1065" if theme == "dark" else "#ede9fe"
        p_fg = "#c4b5fd" if theme == "dark" else "#6d28d9"

    pill_w = max(54, len(pill) * 8 + 26)
    pill_x = 462 - pill_w
    dot_x = pill_x + 11
    text_x = pill_x + 20

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 506 126" width="506" height="126" role="img" aria-label="{escape(title)} — {escape(pill)}">
  <defs>
    <clipPath id="clip"><rect x="8" y="8" width="490" height="110" rx="14"/></clipPath>
    <linearGradient id="tileShade" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0.16"/>
    </linearGradient>
  </defs>
  <style>
    .tag {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.5px; font-weight: 700; fill: {accent_hex}; letter-spacing: 0.9px; }}
    .title {{ font-family: 'Segoe UI', -apple-system, Roboto, sans-serif; font-size: 16.5px; font-weight: 700; fill: {t['text']}; }}
    .desc {{ font-family: 'Segoe UI', -apple-system, Roboto, sans-serif; font-size: 11.8px; fill: {t['muted']}; }}
    .live {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9px; font-weight: 700; fill: {p_fg}; letter-spacing: 0.8px; }}
    .bob {{ animation: bobY 3.8s ease-in-out infinite; }}
    @keyframes bobY {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-2.4px); }} }}
    .arr {{ animation: arrMove 2.2s ease-in-out infinite; }}
    @keyframes arrMove {{ 0%, 100% {{ transform: translate(0px, 0px); }} 50% {{ transform: translate(2.5px, -2.5px); }} }}
  </style>
  <g clip-path="url(#clip)">
    <rect x="8" y="8" width="490" height="110" fill="{card_bg}"/>
    <rect x="26" y="8" width="102" height="3.2" rx="1.6" fill="{accent_hex}"/>

    <!-- Watermark Icon -->
    <g transform="translate(418, 16) rotate(-10) scale(4.8)" fill="{accent_hex}" opacity="0.09">
      {icon_svg}
    </g>

    <!-- App Icon Tile -->
    <rect x="26" y="39" width="48" height="48" rx="13" fill="{icon_bg}"/>
    <rect x="26" y="39" width="48" height="48" rx="13" fill="url(#tileShade)"/>
    <g class="bob">
      <g transform="translate(38, 51)" fill="#ffffff">
        {icon_svg}
      </g>
    </g>

    <!-- Text Content -->
    <text x="88" y="44" class="tag">{escape(tag)}</text>
    <text x="88" y="69" class="title">{escape(title)}</text>
    <text x="88" y="92" class="desc">{escape(desc)}</text>

    <!-- Status Pill + Arrow -->
    <rect x="{pill_x}" y="24" width="{pill_w}" height="18" rx="9" fill="{p_bg}" fill-opacity="0.94"/>
    <circle cx="{dot_x}" cy="33" r="3" fill="{p_fg}">
      <animate attributeName="opacity" values="1;0.3;1" dur="1.8s" repeatCount="indefinite"/>
    </circle>
    <text x="{text_x}" y="36" class="live">{escape(pill)}</text>
    <g class="arr">
      <g transform="translate(468, 26)" fill="none" stroke="{accent_hex}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
        <path d="M3 11L11 3M5 3h6v6"/>
      </g>
    </g>

    <rect x="8.75" y="8.75" width="488.5" height="108.5" rx="13.25" fill="none" stroke="{card_border}" stroke-opacity="0.65" stroke-width="1.3"/>
  </g>
</svg>"""


def build_coding_showcase(theme: str) -> str:
    t = THEMES[theme]
    code_bg = "#070b14" if theme == "dark" else "#f8fafc"
    bar_bg = "#0e1526" if theme == "dark" else "#e2e8f0"
    lines = [
        (1, f'<tspan fill="{t["code_kw"]}">const</tspan> <tspan fill="{t["code_fn"]}">yasiru</tspan> = {{'),
        (2, f'  <tspan fill="{t["code_key"]}">name</tspan>: <tspan fill="{t["code_str"]}">"Yasiru Thushmitha"</tspan>,'),
        (3, f'  <tspan fill="{t["code_key"]}">roles</tspan>: [<tspan fill="{t["code_str"]}">"Web Dev"</tspan>, <tspan fill="{t["code_str"]}">"Software"</tspan>, <tspan fill="{t["code_str"]}">"Security"</tspan>],'),
        (4, f'  <tspan fill="{t["code_key"]}">stack</tspan>: [<tspan fill="{t["code_str"]}">"Rust"</tspan>, <tspan fill="{t["code_str"]}">"TS"</tspan>, <tspan fill="{t["code_str"]}">"Node"</tspan>, <tspan fill="{t["code_str"]}">"React"</tspan>],'),
        (5, f'  <tspan fill="{t["code_key"]}">focus</tspan>: <tspan fill="{t["code_str"]}">"Clean code &amp; strong security"</tspan>,'),
        (6, f'  <tspan fill="{t["code_key"]}">motto</tspan>: <tspan fill="{t["code_str"]}">"Every detail has a reason to exist"</tspan>,'),
        (7, f'}};  <tspan fill="{t["code_cm"]}">// @ythushmitha-coder</tspan>'),
    ]
    rows = []
    y = 66
    for idx, content in lines:
        rows.append(
            f'  <text x="20" y="{y}" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="11.5" fill="{t["dim"]}">{idx}</text>'
            f'<text x="44" y="{y}" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="12" fill="{t["text_sub"]}">{content}</text>'
        )
        y += 22
    rows_svg = "\n".join(rows)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 590 220" width="590" height="220" role="img" aria-label="Clean Architecture and Coding Profile">
  <defs>
    <clipPath id="codeClip"><rect x="1" y="1" width="588" height="218" rx="15"/></clipPath>
  </defs>
  <style>
    .cur {{ animation: blink 1s step-end infinite; }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
    .hl {{ animation: sweep 5.5s ease-in-out infinite; }}
    @keyframes sweep {{
      0%, 100% {{ transform: translateY(0px); opacity: 0.14; }}
      50% {{ transform: translateY(88px); opacity: 0.2; }}
    }}
  </style>
  <g clip-path="url(#codeClip)">
    <rect x="1" y="1" width="588" height="218" rx="15" fill="{code_bg}"/>
    <!-- Window Chrome -->
    <rect x="0" y="0" width="590" height="36" fill="{bar_bg}"/>
    <circle cx="20" cy="18" r="5" fill="#ff5f56"/>
    <circle cx="38" cy="18" r="5" fill="#ffbd2e"/>
    <circle cx="56" cy="18" r="5" fill="#27c93f"/>
    <text x="80" y="22" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" font-weight="600" fill="{t['muted']}">profile.config.ts</text>
    <rect x="492" y="9" width="82" height="18" rx="9" fill="{t['pill_bg']}"/>
    <text x="533" y="21" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9" font-weight="700" fill="{t['pill_text']}">VERIFIED</text>

    <!-- Moving active line highlight -->
    <rect x="0" y="51" width="590" height="22" fill="{t['cyan']}" class="hl"/>

{rows_svg}

    <rect x="275" y="185" width="7.5" height="14" rx="1" fill="{t['cyan']}" class="cur"/>
    <line x1="0" y1="36" x2="590" y2="36" stroke="{t['border']}" stroke-width="1"/>
  </g>
  <rect x="1" y="1" width="588" height="218" rx="15" fill="none" stroke="{t['border']}" stroke-width="1.4"/>
</svg>"""


def build_terminal_art(theme: str) -> str:
    t = THEMES[theme]
    bg = "#070b14" if theme == "dark" else "#f1f5f9"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 220" width="370" height="220" role="img" aria-label="Security &amp; Rust Build Console">
  <defs>
    <linearGradient id="prog" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['emerald']}"/>
    </linearGradient>
    <clipPath id="tc"><rect x="1" y="1" width="368" height="218" rx="15"/></clipPath>
  </defs>
  <style>
    .m {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 11px; }}
  </style>
  <g clip-path="url(#tc)">
    <rect x="1" y="1" width="368" height="218" rx="15" fill="{bg}"/>
    <rect x="0" y="0" width="370" height="34" fill="{t['panel_alt']}"/>
    <text x="16" y="21" class="m" font-weight="700" fill="{t['cyan']}">~/yasiruind $</text>
    <text x="114" y="21" class="m" fill="{t['muted']}">security-check --all</text>

    <text x="18" y="60" class="m" fill="{t['emerald']}">[OK]</text>
    <text x="58" y="60" class="m" fill="{t['text_sub']}">cargo build --release</text>

    <text x="18" y="84" class="m" fill="{t['emerald']}">[OK]</text>
    <text x="58" y="84" class="m" fill="{t['text_sub']}">static audit &amp; threat model</text>

    <text x="18" y="108" class="m" fill="{t['sky']}">[INFO]</text>
    <text x="68" y="108" class="m" fill="{t['muted']}">target: x86_64-pc-windows-gnu</text>

    <text x="18" y="132" class="m" fill="{t['amber']}">[SCAN]</text>
    <text x="68" y="132" class="m" fill="{t['muted']}">verifying sha256 checksums...</text>

    <!-- Animated Progress Bar -->
    <rect x="18" y="148" width="334" height="10" rx="5" fill="{t['border']}"/>
    <rect x="18" y="148" width="220" height="10" rx="5" fill="url(#prog)">
      <animate attributeName="width" values="60;334;334;60" keyTimes="0;0.55;0.88;1" dur="4.8s" repeatCount="indefinite"/>
    </rect>

    <!-- Status Badges Row -->
    <rect x="18" y="176" width="102" height="24" rx="8" fill="{t['pill_bg']}"/>
    <text x="69" y="191.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{t['pill_text']}">0 CRITICAL</text>

    <rect x="132" y="176" width="102" height="24" rx="8" fill="{t['cyan_pill_bg']}"/>
    <text x="183" y="191.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{t['cyan']}">CLEAN CODE</text>

    <rect x="246" y="176" width="106" height="24" rx="8" fill="{t['violet_pill_bg']}"/>
    <text x="299" y="191.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="9.5" font-weight="700" fill="{t['indigo']}">FAST BUILD</text>
  </g>
  <rect x="1" y="1" width="368" height="218" rx="15" fill="none" stroke="{t['border']}" stroke-width="1.4"/>
</svg>"""


def build_architecture(theme: str) -> str:
    t = THEMES[theme]
    stages = [
        (30, "01", "DISCOVER", "Scope &amp; Model", "Threats · specs · UX", t["cyan"]),
        (274, "02", "ARCHITECT", "Clean Systems", "Rust · TS · Node.js", t["sky"]),
        (518, "03", "SECURE", "Audit &amp; Harden", "Least privilege · checks", t["indigo"]),
        (762, "04", "SHIP", "Build &amp; Automate", "CI/CD · checksums · live", t["emerald"]),
    ]
    cards = []
    for x, num, title, sub, meta, col in stages:
        cards.append(f"""  <g>
    <rect x="{x}" y="38" width="208" height="106" rx="14" fill="{t['panel_soft']}" stroke="{t['border']}" stroke-width="1.3"/>
    <rect x="{x + 18}" y="38" width="70" height="3.2" rx="1.6" fill="{col}"/>
    <rect x="{x + 18}" y="54" width="34" height="20" rx="6" fill="{col}" fill-opacity="0.16"/>
    <text x="{x + 35}" y="68" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{col}">{num}</text>
    <text x="{x + 62}" y="69" font-family="'Segoe UI', -apple-system, Roboto, sans-serif" font-size="14" font-weight="800" fill="{t['text']}" letter-spacing="0.6">{title}</text>
    <text x="{x + 18}" y="97" font-family="'Segoe UI', -apple-system, Roboto, sans-serif" font-size="12.5" font-weight="600" fill="{t['text_sub']}">{sub}</text>
    <text x="{x + 18}" y="120" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" fill="{t['dim']}">{meta}</text>
  </g>""")
    connectors = []
    for idx, x_start in enumerate([238, 482, 726]):
        x_end = x_start + 36
        delay = f"{idx * 0.9}s"
        col = [t["cyan"], t["indigo"], t["emerald"]][idx]
        connectors.append(f"""  <line x1="{x_start}" y1="91" x2="{x_end}" y2="91" stroke="{t['border']}" stroke-width="2" stroke-dasharray="4 4"/>
  <circle cy="91" r="4.2" fill="{col}">
    <animate attributeName="cx" from="{x_start}" to="{x_end}" dur="1.8s" begin="{delay}" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0;1;1;0" dur="1.8s" begin="{delay}" repeatCount="indefinite"/>
  </circle>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 174" width="1000" height="174" role="img" aria-label="Engineering Pipeline: Discover, Architect, Secure, Ship">
  <defs>
    <linearGradient id="topL" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="50%" stop-color="{t['indigo']}"/>
      <stop offset="100%" stop-color="{t['emerald']}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="998" height="172" rx="16" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.4"/>
  <text x="30" y="25" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" font-weight="700" fill="{t['dim']}" letter-spacing="1.2">END-TO-END ENGINEERING PIPELINE</text>
  <text x="970" y="25" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" font-weight="700" fill="{t['emerald']}" letter-spacing="1">● ACTIVE WORKFLOW</text>
{chr(10).join(connectors)}
{chr(10).join(cards)}
  <rect x="30" y="158" width="940" height="2.6" rx="1.3" fill="{t['border']}"/>
  <rect x="30" y="158" width="220" height="2.6" rx="1.3" fill="url(#topL)">
    <animate attributeName="x" from="30" to="750" dur="4.6s" repeatCount="indefinite"/>
  </rect>
</svg>"""


def build_about(theme: str) -> str:
    t = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 206" width="1000" height="206" role="img" aria-label="About Yasiru Thushmitha and Self-Updating Profile Automation">
  <defs>
    <linearGradient id="ag" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['emerald']}"/>
    </linearGradient>
  </defs>
  <style>
    .h {{ font-family: 'Segoe UI', -apple-system, Roboto, sans-serif; font-size: 16.5px; font-weight: 800; fill: {t['text']}; }}
    .ey {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.8px; font-weight: 700; fill: {t['cyan']}; letter-spacing: 1.1px; }}
    .p {{ font-family: 'Segoe UI', -apple-system, Roboto, sans-serif; font-size: 12.6px; fill: {t['text_sub']}; }}
    .b {{ font-family: 'Segoe UI', -apple-system, Roboto, sans-serif; font-size: 12px; fill: {t['muted']}; }}
    .m {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: {t['text']}; }}
    .ms {{ font-family: 'JetBrains Mono', Consolas, monospace; font-size: 9.5px; fill: {t['dim']}; }}
  </style>
  <!-- Left Card: About -->
  <rect x="1" y="1" width="590" height="204" rx="16" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.4"/>
  <rect x="26" y="1" width="110" height="3.2" rx="1.6" fill="url(#ag)"/>
  <text x="26" y="34" class="ey">ABOUT YASIRU</text>
  <text x="26" y="60" class="h">Building purposeful, security-aware software.</text>
  <text x="26" y="85" class="p">I care about readable code, clean design, and systems that do exactly</text>
  <text x="26" y="104" class="p">what they're supposed to do — without unnecessary complexity or bloat.</text>

  <circle cx="33" cy="130" r="3.4" fill="{t['cyan']}"/>
  <text x="46" y="134" class="b"><tspan fill="{t['text']}" font-weight="600">Exploring:</tspan> Cybersecurity research &amp; open-source tooling</text>

  <circle cx="33" cy="154" r="3.4" fill="{t['indigo']}"/>
  <text x="46" y="158" class="b"><tspan fill="{t['text']}" font-weight="600">Learning:</tspan> Systems-level engineering with Rust &amp; low-level APIs</text>

  <circle cx="33" cy="178" r="3.4" fill="{t['emerald']}"/>
  <text x="46" y="182" class="b"><tspan fill="{t['text']}" font-weight="600">Ask me about:</tspan> Web dev, Node.js, Rust, Windows utilities &amp; security</text>

  <!-- Right Card: Live Automation Pipeline -->
  <rect x="612" y="1" width="387" height="204" rx="16" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.4"/>
  <rect x="636" y="1" width="100" height="3.2" rx="1.6" fill="{t['emerald']}"/>
  <text x="636" y="34" class="ey" fill="{t['emerald']}">SELF-UPDATING PROFILE</text>
  <text x="636" y="59" class="h">GitHub Actions Sync</text>

  <!-- Automation Steps -->
  <rect x="636" y="76" width="339" height="32" rx="9" fill="{t['panel_soft']}" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="653" cy="92" r="4" fill="{t['cyan']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.1s" repeatCount="indefinite"/>
  </circle>
  <text x="667" y="96" class="m">01 · Hourly Cron</text>
  <text x="959" y="96" text-anchor="end" class="ms">0 * * * *</text>

  <rect x="636" y="116" width="339" height="32" rx="9" fill="{t['panel_soft']}" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="653" cy="132" r="4" fill="{t['indigo']}">
    <animate attributeName="opacity" values="0.35;1;0.35" dur="2.1s" repeatCount="indefinite"/>
  </circle>
  <text x="667" y="136" class="m">02 · today.py</text>
  <text x="959" y="136" text-anchor="end" class="ms">GitHub API fetch</text>

  <rect x="636" y="156" width="339" height="32" rx="9" fill="{t['panel_soft']}" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="653" cy="172" r="4" fill="{t['emerald']}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.1s" begin="0.7s" repeatCount="indefinite"/>
  </circle>
  <text x="667" y="176" class="m">03 · Commit SVGs</text>
  <text x="959" y="176" text-anchor="end" class="ms">dark &amp; light cards</text>
</svg>"""


def build_journey(theme: str) -> str:
    t = THEMES[theme]
    nodes = [
        (110, "PHASE 01", "Web Foundations", "HTML · CSS · JS · UI", t["cyan"]),
        (305, "PHASE 02", "Full-Stack Dev", "React · Node.js · APIs", t["sky"]),
        (500, "PHASE 03", "Security Research", "Auditing · Privacy tools", t["indigo"]),
        (695, "2026", "Rust &amp; Tooling", "queststub-v1 · native UI", t["violet"]),
        (890, "NEXT", "Open Source", "Secure systems at scale", t["emerald"]),
    ]
    items = []
    for idx, (cx, phase, title, desc, col) in enumerate(nodes):
        delay = f"{idx * 0.65}s"
        items.append(f"""  <g>
    <circle cx="{cx}" cy="96" r="14" fill="{col}" fill-opacity="0.18">
      <animate attributeName="r" values="11;19;11" dur="3.4s" begin="{delay}" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.7;0.12;0.7" dur="3.4s" begin="{delay}" repeatCount="indefinite"/>
    </circle>
    <circle cx="{cx}" cy="96" r="7" fill="{t['panel']}" stroke="{col}" stroke-width="3"/>
    <text x="{cx}" y="66" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" font-weight="700" fill="{col}" letter-spacing="0.8">{phase}</text>
    <text x="{cx}" y="132" text-anchor="middle" font-family="'Segoe UI', -apple-system, Roboto, sans-serif" font-size="13.5" font-weight="700" fill="{t['text']}">{title}</text>
    <text x="{cx}" y="151" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" fill="{t['dim']}">{desc}</text>
  </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 176" width="1000" height="176" role="img" aria-label="Engineering Journey Roadmap">
  <defs>
    <linearGradient id="tl" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="35%" stop-color="{t['sky']}"/>
      <stop offset="65%" stop-color="{t['indigo']}"/>
      <stop offset="100%" stop-color="{t['emerald']}"/>
    </linearGradient>
    <linearGradient id="tlPulse" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{t['emerald']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="998" height="174" rx="16" fill="{t['panel']}" stroke="{t['border']}" stroke-width="1.4"/>
  <text x="30" y="28" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" font-weight="700" fill="{t['dim']}" letter-spacing="1.2">ENGINEERING PATHWAY &amp; MILESTONES</text>
  <text x="970" y="28" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" font-weight="700" fill="{t['cyan']}" letter-spacing="0.9">ALWAYS LEARNING</text>

  <!-- Main Timeline Rail -->
  <line x1="78" y1="96" x2="922" y2="96" stroke="{t['border']}" stroke-width="4" stroke-linecap="round"/>
  <line x1="78" y1="96" x2="922" y2="96" stroke="url(#tl)" stroke-width="3.2" stroke-linecap="round" opacity="0.85"/>
  <rect x="78" y="94" width="140" height="4" rx="2" fill="url(#tlPulse)">
    <animate attributeName="x" from="78" to="782" dur="4.4s" repeatCount="indefinite"/>
  </rect>

{chr(10).join(items)}
</svg>"""


def build_coding_desk(theme: str) -> str:
    t = THEMES[theme]
    desk = "#1e293b" if theme == "dark" else "#cbd5e1"
    mon_bg = "#070d19" if theme == "dark" else "#0f172a"
    stand = "#334155" if theme == "dark" else "#64748b"
    mug = "#f8fafc" if theme == "dark" else "#e2e8f0"
    glow_op = "0.24" if theme == "dark" else "0.1"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 180" width="420" height="180" role="img" aria-label="Developer Desk Illustration">
  <defs>
    <radialGradient id="deskGlow" cx="50%" cy="48%" r="45%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="scrG" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="{t['violet']}" stop-opacity="0.18"/>
    </linearGradient>
  </defs>
  <style>
    .flt1 {{ animation: f1 4s ease-in-out infinite; }}
    .flt2 {{ animation: f1 4.8s ease-in-out infinite 1s; }}
    @keyframes f1 {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-6px); }} }}
    .steam {{ animation: st 2.8s ease-in-out infinite; }}
    .steam2 {{ animation: st 2.8s ease-in-out infinite 0.9s; }}
    @keyframes st {{
      0% {{ transform: translateY(0); opacity: 0; }}
      40% {{ opacity: 0.65; }}
      100% {{ transform: translateY(-16px); opacity: 0; }}
    }}
  </style>
  <ellipse cx="210" cy="94" rx="170" ry="70" fill="url(#deskGlow)"/>

  <!-- Floating Code Badges -->
  <g class="flt1">
    <rect x="44" y="34" width="54" height="22" rx="6" fill="{t['panel']}" stroke="{t['cyan']}" stroke-opacity="0.6" stroke-width="1"/>
    <text x="71" y="48.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="10.5" font-weight="700" fill="{t['cyan']}">&lt;/&gt;</text>
  </g>
  <g class="flt2">
    <rect x="322" y="28" width="60" height="22" rx="6" fill="{t['panel']}" stroke="{t['emerald']}" stroke-opacity="0.6" stroke-width="1"/>
    <text x="352" y="42.5" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="10" font-weight="700" fill="{t['emerald']}">fn()</text>
  </g>

  <!-- Dual Monitor Setup -->
  <!-- Left secondary monitor -->
  <rect x="86" y="54" width="84" height="60" rx="6" fill="{mon_bg}" stroke="{stand}" stroke-width="2.2"/>
  <rect x="92" y="60" width="72" height="48" rx="3" fill="url(#scrG)"/>
  <line x1="98" y1="70" x2="142" y2="70" stroke="{t['indigo']}" stroke-width="3" stroke-linecap="round"/>
  <line x1="98" y1="80" x2="154" y2="80" stroke="{t['cyan']}" stroke-width="2.5" stroke-linecap="round" opacity="0.8"/>
  <line x1="98" y1="90" x2="132" y2="90" stroke="{t['emerald']}" stroke-width="2.5" stroke-linecap="round" opacity="0.8"/>
  <line x1="98" y1="100" x2="148" y2="100" stroke="{t['muted']}" stroke-width="2" stroke-linecap="round" opacity="0.6"/>
  <rect x="122" y="114" width="12" height="22" fill="{stand}"/>

  <!-- Main Center Monitor -->
  <rect x="150" y="36" width="144" height="86" rx="8" fill="{mon_bg}" stroke="{t['cyan']}" stroke-opacity="0.7" stroke-width="2.2"/>
  <rect x="157" y="43" width="130" height="72" rx="4" fill="url(#scrG)"/>
  <circle cx="166" cy="51" r="2.2" fill="#ff5f56"/>
  <circle cx="174" cy="51" r="2.2" fill="#ffbd2e"/>
  <circle cx="182" cy="51" r="2.2" fill="#27c93f"/>
  <line x1="164" y1="64" x2="232" y2="64" stroke="{t['cyan']}" stroke-width="3" stroke-linecap="round"/>
  <line x1="172" y1="75" x2="262" y2="75" stroke="{t['emerald']}" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="172" y1="86" x2="244" y2="86" stroke="{t['indigo']}" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="172" y1="97" x2="218" y2="97" stroke="{t['amber']}" stroke-width="2.6" stroke-linecap="round"/>
  <rect x="224" y="92" width="5" height="10" rx="1" fill="{t['cyan']}">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>
  <!-- Monitor stand -->
  <rect x="214" y="122" width="16" height="16" fill="{stand}"/>
  <rect x="192" y="136" width="60" height="5" rx="2.5" fill="{stand}"/>

  <!-- Coffee Mug with Animated Steam -->
  <g transform="translate(314, 114)">
    <path d="M 8 -4 Q 4 -10 8 -14" fill="none" stroke="{t['muted']}" stroke-width="1.6" stroke-linecap="round" class="steam"/>
    <path d="M 15 -4 Q 19 -10 15 -14" fill="none" stroke="{t['muted']}" stroke-width="1.6" stroke-linecap="round" class="steam2"/>
    <rect x="0" y="0" width="22" height="25" rx="4" fill="{mug}" stroke="{stand}" stroke-width="1.2"/>
    <path d="M 22 6 C 29 6 29 18 22 18" fill="none" stroke="{stand}" stroke-width="2"/>
    <rect x="4" y="10" width="14" height="5" rx="1.5" fill="{t['cobalt']}"/>
  </g>

  <!-- Keyboard -->
  <rect x="148" y="143" width="116" height="6" rx="2" fill="{stand}"/>
  <!-- Desk Surface -->
  <rect x="26" y="149" width="368" height="8" rx="4" fill="{desk}"/>
  <rect x="46" y="157" width="328" height="2.4" rx="1.2" fill="{t['cyan']}" opacity="0.4"/>
</svg>"""


def build_footer(theme: str) -> str:
    t = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 58" width="1000" height="58" role="img" aria-label="Designed and Automated by Yasiru Thushmitha">
  <defs>
    <linearGradient id="fl" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['cyan']}" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="{t['indigo']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="fb" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{t['emerald']}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{t['indigo']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="0" y1="12" x2="1000" y2="12" stroke="{t['border']}" stroke-width="1.2"/>
  <line x1="0" y1="12" x2="1000" y2="12" stroke="url(#fl)" stroke-width="1.6"/>
  <rect x="-180" y="10.5" width="180" height="3" rx="1.5" fill="url(#fb)">
    <animate attributeName="x" from="-180" to="1000" dur="3.6s" repeatCount="indefinite"/>
  </rect>
  <text x="500" y="40" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{t['muted']}" letter-spacing="0.6">Designed &amp; Automated by Yasiru Thushmitha  •  yasiruind.space  •  Clean code · Strong security</text>
</svg>"""


def main() -> None:
    # 1. Badges (exact 20px flat style)
    badges = [
        ("portfolio.svg", "Portfolio", "#0284C7", 86.2,
         '<path d="M4 4h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-6v2h3v2H7v-2h3v-2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm1.5 3.5a1 1 0 1 0 0 2 1 1 0 0 0 0-2zm3 0a1 1 0 1 0 0 2 1 1 0 0 0 0-2z"/>'),
        ("github.svg", "GitHub", "#334155", 80.0,
         '<path d="M12 .5a11.5 11.5 0 0 0-3.64 22.4c.58.1.79-.25.79-.55v-2.1c-3.2.7-3.88-1.38-3.88-1.38-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.7 0-1.26.45-2.29 1.19-3.1-.12-.29-.52-1.46.11-3.04 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.58.23 2.75.11 3.04.74.81 1.19 1.84 1.19 3.1 0 4.43-2.69 5.4-5.26 5.69.41.36.78 1.06.78 2.13v3.16c0 .31.21.66.8.55A11.5 11.5 0 0 0 12 .5z"/>'),
        ("x.svg", "X / Twitter", "#0f172a", 92.0,
         '<path d="M18.9 2H22l-6.8 7.8L23 22h-6.2l-4.9-6.4L6.3 22H3.2l7.3-8.4L1 2h6.3l4.4 5.8L18.9 2zm-1.1 18h1.7L6.7 3.9H4.9L17.8 20z"/>'),
        ("telegram.svg", "Telegram", "#26A5E4", 88.0,
         '<path d="M21.9 4.3a1 1 0 0 0-1.3-1.1L2.6 10.3a.9.9 0 0 0 .1 1.7l4.6 1.5 1.8 5.4a.9.9 0 0 0 1.5.4l2.7-2.6 4.7 3.5a1 1 0 0 0 1.6-.6l2.3-15.3zM8.5 12.8l9.2-5.7-7.1 7-.4 3.4-1.7-4.7z"/>'),
        ("discord.svg", "Discord", "#5865F2", 84.0,
         '<path d="M20.3 4.4A19.6 19.6 0 0 0 15.4 3l-.6 1.3a17.6 17.6 0 0 0-5.6 0L8.6 3a19.5 19.5 0 0 0-4.9 1.4C.6 9 -.3 13.5.1 17.9A19.7 19.7 0 0 0 6.1 21l1.3-2.1a12.8 12.8 0 0 1-2-.9l.5-.4a14 14 0 0 0 12.2 0l.5.4c-.6.4-1.3.7-2 .9l1.3 2.1a19.6 19.6 0 0 0 6-3.1c.5-5.1-.8-9.5-3.6-13.5zM8.3 15.2c-1.2 0-2.1-1.1-2.1-2.4s.9-2.4 2.1-2.4 2.1 1.1 2.1 2.4-.9 2.4-2.1 2.4zm7.4 0c-1.2 0-2.1-1.1-2.1-2.4s.9-2.4 2.1-2.4 2.1 1.1 2.1 2.4-.9 2.4-2.1 2.4z"/>'),
        ("email.svg", "Email", "#7C3AED", 74.0,
         '<path d="M3 5h18a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2zm9 7.2L4.2 7h15.6L12 12.2zm0 2.1L3.2 8.5V17h17.6V8.5L12 14.3z"/>'),
    ]
    for fname, label, color, w, icon in badges:
        write_svg(f"badges/{fname}", build_badge(label, color, icon, w))

    # 2. Section headers (dark & light)
    headers = [
        ("terminal", "1.", "LIVE TERMINAL PROFILE", "AUTO-SYNCED HOURLY", "4.2s"),
        ("projects", "2.", "FEATURED PROJECTS & BUILDS", "LIVE & OPEN SOURCE", "4.6s"),
        ("pipeline", "3.", "HOW I ENGINEER SYSTEMS", "CLEAN · SECURE · FAST", "4.9s"),
        ("stack", "4.", "TECH STACK & ARSENAL", "LANGUAGES & TOOLS", "4.4s"),
        ("about", "5.", "ABOUT & AUTOMATION", "SELF-UPDATING PROFILE", "4.7s"),
        ("journey", "6.", "ENGINEERING JOURNEY", "CONTINUOUS GROWTH", "5.1s"),
    ]

    # 3. Project cards
    project_cards = [
        {
            "slug": "queststub",
            "tag": "RUST · WINDOWS DESKTOP",
            "title": "QuestStub Utility",
            "desc": "Standalone Rust app, Discord RPC & web installer.",
            "pill": "RUST",
            "accent": "#38bdf8",
            "bg_dark": "#0c1e33",
            "border_dark": "#1d4ed8",
            "icon_bg": "#0284c7",
            "pill_color": "#fb923c",
            "pill_bg_dark": "#431407",
            "icon": '<path d="M12 2 3 7v10l9 5 9-5V7l-9-5zm0 2.3L18.6 8 12 11.7 5.4 8 12 4.3zM5 9.8l6 3.3v6.6l-6-3.3V9.8zm8 9.9v-6.6l6-3.3v6.6l-6 3.3z"/>',
        },
        {
            "slug": "safecleaner",
            "tag": "CYBERSECURITY · PRIVACY",
            "title": "SafeCleaner",
            "desc": "Security-focused system cleaning & privacy utility.",
            "pill": "SEC",
            "accent": "#a78bfa",
            "bg_dark": "#1a1333",
            "border_dark": "#6d28d9",
            "icon_bg": "#7c3aed",
            "pill_color": "#c4b5fd",
            "pill_bg_dark": "#2e1065",
            "icon": '<path d="M12 2 4 5.5v6c0 5.1 3.4 9.8 8 11 4.6-1.2 8-5.9 8-11v-6L12 2zm-1.1 13.7-3.4-3.4 1.4-1.4 2 2 4.5-4.5 1.4 1.4-5.9 5.9z"/>',
        },
        {
            "slug": "portfolio",
            "tag": "WEB · PERSONAL BRAND",
            "title": "YasiruIND Portfolio",
            "desc": "Interactive showcase of engineering & design work.",
            "pill": "LIVE",
            "accent": "#34d399",
            "bg_dark": "#0a2420",
            "border_dark": "#047857",
            "icon_bg": "#059669",
            "pill_color": "#34d399",
            "pill_bg_dark": "#064e3b",
            "icon": '<path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm6.9 6h-3.1a14 14 0 0 0-1.4-3.6A8 8 0 0 1 18.9 8zM12 4a11.7 11.7 0 0 1 1.9 4h-3.8A11.7 11.7 0 0 1 12 4zM4.3 14a8 8 0 0 1 0-4h3.3a16.5 16.5 0 0 0 0 4zm.8 2h3.1a14 14 0 0 0 1.4 3.6A8 8 0 0 1 5.1 16zm3.1-8H5.1a8 8 0 0 1 4.5-3.6A14 14 0 0 0 8.2 8zM12 20a11.7 11.7 0 0 1-1.9-4h3.8A11.7 11.7 0 0 1 12 20zm2.3-6H9.7a14.4 14.4 0 0 1 0-4h4.6a14.4 14.4 0 0 1 0 4zm.1 5.6a14 14 0 0 0 1.4-3.6h3.1a8 8 0 0 1-4.5 3.6zm2-5.6a16.5 16.5 0 0 0 0-4h3.3a8 8 0 0 1 0 4z"/>',
        },
        {
            "slug": "discord",
            "tag": "COMMUNITY · DEVELOPERS",
            "title": "Discord Hub",
            "desc": "Connect, collaborate & discuss software & security.",
            "pill": "LIVE",
            "accent": "#818cf8",
            "bg_dark": "#151936",
            "border_dark": "#4338ca",
            "icon_bg": "#4f46e5",
            "pill_color": "#818cf8",
            "pill_bg_dark": "#1e1b4b",
            "icon": '<path d="M20.3 4.4A19.6 19.6 0 0 0 15.4 3l-.6 1.3a17.6 17.6 0 0 0-5.6 0L8.6 3a19.5 19.5 0 0 0-4.9 1.4C.6 9 -.3 13.5.1 17.9A19.7 19.7 0 0 0 6.1 21l1.3-2.1a12.8 12.8 0 0 1-2-.9l.5-.4a14 14 0 0 0 12.2 0l.5.4c-.6.4-1.3.7-2 .9l1.3 2.1a19.6 19.6 0 0 0 6-3.1c.5-5.1-.8-9.5-3.6-13.5zM8.3 15.2c-1.2 0-2.1-1.1-2.1-2.4s.9-2.4 2.1-2.4 2.1 1.1 2.1 2.4-.9 2.4-2.1 2.4zm7.4 0c-1.2 0-2.1-1.1-2.1-2.4s.9-2.4 2.1-2.4 2.1 1.1 2.1 2.4-.9 2.4-2.1 2.4z"/>',
        },
    ]

    for theme in ("dark", "light"):
        write_svg(f"hero-{theme}.svg", build_hero(theme))
        for slug, num, title, right, dur in headers:
            write_svg(f"headers/{slug}-{theme}.svg", build_header(num, title, right, theme, dur))
        write_svg(f"projects-showcase-{theme}.svg", build_projects_showcase(theme))
        write_svg(f"illustrations/security-shield-{theme}.svg", build_security_illustration(theme))
        for card in project_cards:
            write_svg(
                f"cards/{card['slug']}-{theme}.svg",
                build_project_card(
                    theme,
                    card["tag"],
                    card["title"],
                    card["desc"],
                    card["pill"],
                    card["accent"],
                    card["bg_dark"],
                    card["border_dark"],
                    card["icon_bg"],
                    card["icon"],
                    card["pill_color"],
                    card["pill_bg_dark"],
                ),
            )
        write_svg(f"coding-showcase-{theme}.svg", build_coding_showcase(theme))
        write_svg(f"illustrations/terminal-art-{theme}.svg", build_terminal_art(theme))
        write_svg(f"architecture-{theme}.svg", build_architecture(theme))
        write_svg(f"about-{theme}.svg", build_about(theme))
        write_svg(f"journey-{theme}.svg", build_journey(theme))
        write_svg(f"illustrations/coding-desk-{theme}.svg", build_coding_desk(theme))
        write_svg(f"footer-{theme}.svg", build_footer(theme))

    print("Generated all dark & light SVG assets successfully.")


if __name__ == "__main__":
    main()
