#!/usr/bin/env python3
"""
World-class SVG visual generator for ndabney562 GitHub profile and public repos.
Generates dark & light mode assets with real high-res project screenshots,
iPhone device mockups, studio glass aesthetics, true architectural connectors,
and uniform responsive grids.
"""

from __future__ import annotations

import base64
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SCREENSHOTS = ASSETS / "screenshots"

SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'SF Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

THEMES = {
    "dark": {
        "bg0": "#070B14",
        "bg1": "#0D1526",
        "surface": "#0E172A",
        "surface2": "#131F38",
        "surface_op": "0.88",
        "border": "#FFFFFF",
        "border_op": "0.11",
        "dot": "#FFFFFF",
        "dot_op": "0.065",
        "ink": "#F8FAFC",
        "sub": "#CBD5E1",
        "muted": "#94A3B8",
        "pill_bg_op": "0.14",
        "pill_bd_op": "0.38",
        "btn_bg": "#F8FAFC",
        "btn_bg_op": "0.08",
        "btn_bd": "#FFFFFF",
        "btn_bd_op": "0.18",
        "fade_color": "#0A101E",
        "accents": {
            "hive": ("#F59E0B", "#FBBF24"),
            "world": ("#10B981", "#34D399"),
            "web": ("#A78BFA", "#C4B5FD"),
            "ai": ("#38BDF8", "#7DD3FC"),
            "arcade": ("#FB7185", "#FDA4AF"),
            "neutral": ("#94A3B8", "#CBD5E1"),
        },
    },
    "light": {
        "bg0": "#FFFFFF",
        "bg1": "#F4F7FB",
        "surface": "#FFFFFF",
        "surface2": "#F8FAFC",
        "surface_op": "0.94",
        "border": "#0F172A",
        "border_op": "0.10",
        "dot": "#0F172A",
        "dot_op": "0.055",
        "ink": "#0F172A",
        "sub": "#334155",
        "muted": "#64748B",
        "pill_bg_op": "0.10",
        "pill_bd_op": "0.30",
        "btn_bg": "#0F172A",
        "btn_bg_op": "0.05",
        "btn_bd": "#0F172A",
        "btn_bd_op": "0.14",
        "fade_color": "#F9FBFD",
        "accents": {
            "hive": ("#D97706", "#B45309"),
            "world": ("#059669", "#047857"),
            "web": ("#7C3AED", "#6D28D9"),
            "ai": ("#0284C7", "#0369A1"),
            "arcade": ("#E11D48", "#BE123C"),
            "neutral": ("#475569", "#334155"),
        },
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def b64_img(filename: str) -> str:
    data = (SCREENSHOTS / filename).read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(data).decode("ascii")


def write_svg(rel_path: str, content: str) -> None:
    target = ASSETS / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content.strip() + "\n", encoding="utf-8")


def base_defs(uid: str, w: int, h: int, rx: int, theme: str, accent: str, accent2: str, glow_x: int, glow_y: int) -> str:
    t = THEMES[theme]
    glow_op = "0.22" if theme == "dark" else "0.11"
    glow2_op = "0.14" if theme == "dark" else "0.07"
    return f"""
  <defs>
    <linearGradient id="bg_{uid}" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{t['bg0']}"/>
      <stop offset="100%" stop-color="{t['bg1']}"/>
    </linearGradient>
    <radialGradient id="glow_{uid}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({glow_x} {glow_y}) rotate(90) scale({int(h*0.95)} {int(w*0.42)})">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2_{uid}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({int(w*0.18)} {int(h*0.12)}) rotate(90) scale({int(h*0.7)} {int(w*0.3)})">
      <stop offset="0%" stop-color="{accent2}" stop-opacity="{glow2_op}"/>
      <stop offset="100%" stop-color="{accent2}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="topedge_{uid}" x1="0" y1="0" x2="{w}" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0"/>
      <stop offset="18%" stop-color="{accent}" stop-opacity="0.85"/>
      <stop offset="55%" stop-color="{accent2}" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="{accent2}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="dots_{uid}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{t['dot']}" fill-opacity="{t['dot_op']}"/>
    </pattern>
    <clipPath id="clip_{uid}">
      <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="{rx}"/>
    </clipPath>
  </defs>"""


# ---------------------------------------------------------------------------
# 1. PROFILE HERO BANNER (960 x 284) — EDITORIAL + REAL SHIPPING VELOCITY HUD
# ---------------------------------------------------------------------------
def build_profile_hero(theme: str) -> str:
    t = THEMES[theme]
    amber, _ = t["accents"]["hive"]
    emerald, emerald2 = t["accents"]["world"]
    sky, _ = t["accents"]["ai"]
    rose, _ = t["accents"]["arcade"]
    uid = f"hero_{theme}"
    w, h = 960, 284
    hud_bg = "#0A1222" if theme == "dark" else "#FFFFFF"
    hud_bd = "#FFFFFF" if theme == "dark" else "#0F172A"
    hud_bd_op = "0.13" if theme == "dark" else "0.10"
    title_grad_0 = "#FFFFFF" if theme == "dark" else "#0F172A"
    title_grad_1 = "#CBD5E1" if theme == "dark" else "#334155"

    # Real 10-week GitHub contribution velocity (ndabney562, verified via GraphQL)
    weeks = [243, 84, 78, 365, 138, 64, 26, 31, 296, 370]
    max_w = max(weeks)
    x0, y_base, sw, sh = 18, 126, 298, 52
    pts = []
    for i, val in enumerate(weeks):
        px = x0 + (sw * i) / (len(weeks) - 1)
        py = y_base - (val / max_w) * sh
        pts.append((px, py))
    line_d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts)
    area_d = line_d + f" L {x0+sw:.1f} {y_base:.1f} L {x0:.1f} {y_base:.1f} Z"
    dots_svg = "".join(
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.8" fill="{emerald2 if i >= len(pts)-2 else emerald}"/>'
        for i, (px, py) in enumerate(pts)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <style>
    @keyframes pulse_{uid} {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.42; transform: scale(0.84); }}
    }}
    .pulse_{uid} {{ transform-box: fill-box; transform-origin: center; animation: pulse_{uid} 2.6s ease-in-out infinite; }}
  </style>
{base_defs(uid, w, h, 22, theme, emerald, sky, 760, 140)}
  <defs>
    <linearGradient id="name_{uid}" x1="48" y1="68" x2="460" y2="136" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{title_grad_0}"/>
      <stop offset="100%" stop-color="{title_grad_1}"/>
    </linearGradient>
    <linearGradient id="spark_{uid}" x1="0" y1="70" x2="0" y2="128" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{emerald}" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{emerald}" stop-opacity="0.0"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#dots_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow2_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topedge_{uid})"/>

    <!-- Left Editorial Column -->
    <g>
      <rect x="48" y="34" width="328" height="28" rx="14" fill="{emerald}" fill-opacity="{t['pill_bg_op']}" stroke="{emerald}" stroke-opacity="{t['pill_bd_op']}"/>
      <circle class="pulse_{uid}" cx="65" cy="48" r="4.2" fill="{emerald}"/>
      <text x="78" y="52" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.3" fill="{emerald}">BROOKLYN, NY · NDABNEY562.GITHUB.IO</text>

      <text x="48" y="122" font-family="{SANS}" font-size="58" font-weight="800" letter-spacing="-2.1" fill="url(#name_{uid})">Noah Dabney</text>

      <text x="48" y="158" font-family="{SANS}" font-size="17.5" font-weight="400" fill="{t['sub']}">
        <tspan x="48" dy="0">Building 6 native Apple apps, continuous-scale 3D</tspan>
        <tspan x="48" dy="26">worlds, Blender/MCP pipelines &amp; $0-API 5-AI tools.</tspan>
      </text>

      <!-- Four refined domain pills -->
      <g transform="translate(48, 218)">
        <rect x="0" y="0" width="122" height="30" rx="9" fill="{emerald}" fill-opacity="{t['pill_bg_op']}" stroke="{emerald}" stroke-opacity="{t['pill_bd_op']}"/>
        <circle cx="15" cy="15" r="3.3" fill="{emerald}"/>
        <text x="26" y="19" font-family="{MONO}" font-size="11" font-weight="600" fill="{emerald}">3D &amp; Blender</text>

        <rect x="130" y="0" width="118" height="30" rx="9" fill="{amber}" fill-opacity="{t['pill_bg_op']}" stroke="{amber}" stroke-opacity="{t['pill_bd_op']}"/>
        <circle cx="145" cy="15" r="3.3" fill="{amber}"/>
        <text x="156" y="19" font-family="{MONO}" font-size="11" font-weight="600" fill="{amber}">6 Hive Apps</text>

        <rect x="256" y="0" width="104" height="30" rx="9" fill="{rose}" fill-opacity="{t['pill_bg_op']}" stroke="{rose}" stroke-opacity="{t['pill_bd_op']}"/>
        <circle cx="271" cy="15" r="3.3" fill="{rose}"/>
        <text x="282" y="19" font-family="{MONO}" font-size="11" font-weight="600" fill="{rose}">iOS Games</text>

        <rect x="368" y="0" width="112" height="30" rx="9" fill="{sky}" fill-opacity="{t['pill_bg_op']}" stroke="{sky}" stroke-opacity="{t['pill_bd_op']}"/>
        <circle cx="383" cy="15" r="3.3" fill="{sky}"/>
        <text x="394" y="19" font-family="{MONO}" font-size="11" font-weight="600" fill="{sky}">5-AI Stack</text>
      </g>
    </g>

    <!-- Right Real Shipping Velocity Telemetry HUD -->
    <g transform="translate(578, 30)">
      <rect x="0" y="0" width="334" height="224" rx="18" fill="{hud_bg}" fill-opacity="0.82" stroke="{hud_bd}" stroke-opacity="{hud_bd_op}"/>

      <!-- Top stat header -->
      <text x="18" y="26" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.3" fill="{t['muted']}">GITHUB SHIPPING VELOCITY</text>
      <text x="18" y="56" font-family="{SANS}" font-size="28" font-weight="800" letter-spacing="-0.8" fill="{t['ink']}">1,695</text>
      <text x="98" y="53" font-family="{SANS}" font-size="12" fill="{t['muted']}">contributions / yr</text>
      <rect x="238" y="34" width="78" height="22" rx="7" fill="{emerald}" fill-opacity="{t['pill_bg_op']}" stroke="{emerald}" stroke-opacity="{t['pill_bd_op']}"/>
      <text x="277" y="49" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{emerald}">16 BUILDS</text>

      <!-- Real 10-week sparkline -->
      <line x1="18" y1="126" x2="316" y2="126" stroke="{t['border']}" stroke-opacity="0.10" stroke-width="1"/>
      <path d="{area_d}" fill="url(#spark_{uid})"/>
      <path d="{line_d}" stroke="{emerald}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      {dots_svg}

      <!-- Bottom Stack Bar -->
      <text x="18" y="152" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">CORE STACK</text>
      <text x="316" y="152" text-anchor="end" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{sky}">$0 API · 5-AI</text>
      <rect x="18" y="162" width="90" height="7" rx="3.5" fill="{amber}"/>
      <rect x="112" y="162" width="68" height="7" rx="3.5" fill="{emerald}"/>
      <rect x="184" y="162" width="68" height="7" rx="3.5" fill="{rose}"/>
      <rect x="256" y="162" width="60" height="7" rx="3.5" fill="{sky}"/>

      <!-- Stack legend -->
      <circle cx="22" cy="188" r="3" fill="{amber}"/>
      <text x="30" y="191" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{t['sub']}">Swift</text>
      <circle cx="88" cy="188" r="3" fill="{emerald}"/>
      <text x="96" y="191" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{t['sub']}">Rust/WASM</text>
      <circle cx="176" cy="188" r="3" fill="{rose}"/>
      <text x="184" y="191" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{t['sub']}">TypeScript</text>
      <circle cx="268" cy="188" r="3" fill="{sky}"/>
      <text x="276" y="191" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{t['sub']}">Python</text>

      <!-- Subtle bottom line -->
      <text x="18" y="211" font-family="{MONO}" font-size="9" fill="{t['muted']}">63 µm → 11 AU · iOS · macOS · Blender/MCP · MLX</text>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="22" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 1B. WIDESCREEN FLAGSHIP SPOTLIGHT #1: WORLD SIMULATOR (920 x 312)
# ---------------------------------------------------------------------------
def build_flagship_world_wide(theme: str) -> str:
    t = THEMES[theme]
    emerald, emerald2 = t["accents"]["world"]
    uid = f"flag_world_{theme}"
    w, h = 920, 312
    c1 = b64_img("world-cell.jpg")
    c2 = b64_img("world-earth.jpg")
    c3 = b64_img("world-solar.jpg")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
{base_defs(uid, w, h, 20, theme, emerald, emerald2, 220, 156)}
  <defs>
    <clipPath id="fw_vp_{uid}"><rect x="336" y="16" width="568" height="280" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topedge_{uid})"/>

    <!-- Left Editorial Column -->
    <g>
      <circle cx="34" cy="44" r="3.8" fill="{emerald}"/>
      <text x="46" y="48" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4" fill="{emerald}">FLAGSHIP 01 · RUST / WASM · 3D</text>

      <text x="28" y="92" font-family="{SANS}" font-size="33" font-weight="800" letter-spacing="-1.0" fill="{t['ink']}">World Simulator</text>

      <text x="28" y="126" font-family="{SANS}" font-size="14.5" fill="{t['sub']}">
        <tspan x="28" dy="0">Zoom seamlessly from a 63 µm human cell</tspan>
        <tspan x="28" dy="22">to a Brooklyn block, Planet Earth, and the</tspan>
        <tspan x="28" dy="22">11 AU solar system right in your browser.</tspan>
      </text>

      <!-- Spec pills -->
      <rect x="28" y="196" width="144" height="26" rx="7" fill="{emerald}" fill-opacity="{t['pill_bg_op']}" stroke="{emerald}" stroke-opacity="{t['pill_bd_op']}"/>
      <text x="100" y="213" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="600" fill="{emerald}">CesiumJS + three.js</text>

      <rect x="180" y="196" width="128" height="26" rx="7" fill="{emerald}" fill-opacity="{t['pill_bg_op']}" stroke="{emerald}" stroke-opacity="{t['pill_bd_op']}"/>
      <text x="244" y="213" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="600" fill="{emerald}">Rust WASM Core</text>

      <!-- Primary CTA -->
      <rect x="28" y="244" width="184" height="38" rx="10" fill="{emerald}"/>
      <text x="120" y="268" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="800" fill="#04120E">Play Live in Browser ↗</text>
    </g>

    <!-- Right Widescreen 3-Scale Cinema Strip -->
    <g clip-path="url(#fw_vp_{uid})">
      <image x="336" y="16" width="189" height="280" preserveAspectRatio="xMidYMid slice" href="{c1}"/>
      <image x="526" y="16" width="189" height="280" preserveAspectRatio="xMidYMid slice" href="{c2}"/>
      <image x="716" y="16" width="188" height="280" preserveAspectRatio="xMidYMid slice" href="{c3}"/>
      <line x1="525.5" y1="16" x2="525.5" y2="296" stroke="#070B14" stroke-width="2.5"/>
      <line x1="715.5" y1="16" x2="715.5" y2="296" stroke="#070B14" stroke-width="2.5"/>

      <rect x="346" y="26" width="88" height="22" rx="6" fill="#070B14" fill-opacity="0.84" stroke="#10B981" stroke-opacity="0.7"/>
      <text x="390" y="40" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#34D399">63 µm CELL</text>

      <rect x="536" y="26" width="102" height="22" rx="6" fill="#070B14" fill-opacity="0.84" stroke="#F59E0B" stroke-opacity="0.7"/>
      <text x="587" y="40" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#FBBF24">PLANET EARTH</text>

      <rect x="726" y="26" width="96" height="22" rx="6" fill="#070B14" fill-opacity="0.84" stroke="#38BDF8" stroke-opacity="0.7"/>
      <text x="774" y="40" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#7DD3FC">11 AU ORBIT</text>

      <!-- Continuous Scale Ruler -->
      <rect x="348" y="260" width="544" height="26" rx="8" fill="#070B14" fill-opacity="0.86" stroke="#FFFFFF" stroke-opacity="0.16"/>
      <line x1="366" y1="273" x2="874" y2="273" stroke="#34D399" stroke-opacity="0.35" stroke-width="1"/>
      <circle cx="382" cy="273" r="3" fill="#34D399"/>
      <text x="392" y="276" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#E2E8F0">63 µm Cell</text>
      <circle cx="516" cy="273" r="3" fill="#FBBF24"/>
      <text x="526" y="276" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#E2E8F0">Bay Ridge Block</text>
      <circle cx="672" cy="273" r="3" fill="#F59E0B"/>
      <text x="682" y="276" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#E2E8F0">12,742 km Earth</text>
      <circle cx="818" cy="273" r="3" fill="#38BDF8"/>
      <text x="828" y="276" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#E2E8F0">11 AU</text>
    </g>
    <rect x="336.5" y="16.5" width="567" height="279" rx="14" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 1C. WIDESCREEN FLAGSHIP SPOTLIGHT #2: EUGENEICKS (920 x 296)
# ---------------------------------------------------------------------------
def build_flagship_eugeneicks_wide(theme: str) -> str:
    t = THEMES[theme]
    rose, rose2 = t["accents"]["arcade"]
    uid = f"flag_eug_{theme}"
    w, h = 920, 296
    img_title = b64_img("eugeneicks-title.jpg")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
{base_defs(uid, w, h, 20, theme, rose, rose2, 720, 148)}
  <defs>
    <clipPath id="fe_vp_{uid}"><rect x="16" y="16" width="568" height="264" rx="14"/></clipPath>
    <linearGradient id="fe_fade_{uid}" x1="0" y1="226" x2="0" y2="280" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#070B14" stop-opacity="0"/>
      <stop offset="100%" stop-color="#070B14" stop-opacity="0.88"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topedge_{uid})"/>

    <!-- Left Widescreen Full-Bleed Arcade Hero (exact 2.15:1 aspect match, zero cropping) -->
    <g clip-path="url(#fe_vp_{uid})">
      <image x="16" y="16" width="568" height="264" preserveAspectRatio="xMidYMid slice" href="{img_title}"/>
      <rect x="16" y="226" width="568" height="54" fill="url(#fe_fade_{uid})"/>

      <rect x="26" y="248" width="150" height="22" rx="6" fill="#070B14" fill-opacity="0.86" stroke="#FB7185" stroke-opacity="0.72"/>
      <circle cx="38" cy="259" r="3" fill="#FB7185"/>
      <text x="48" y="262.5" font-family="{MONO}" font-size="9" font-weight="700" fill="#FDA4AF">6.9" APP STORE HERO</text>

      <rect x="444" y="248" width="130" height="22" rx="6" fill="#070B14" fill-opacity="0.86" stroke="#F59E0B" stroke-opacity="0.72"/>
      <text x="509" y="262.5" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" fill="#FBBF24">OFFLINE + GAME CENTER</text>
    </g>
    <rect x="16.5" y="16.5" width="567" height="263" rx="14" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>

    <!-- Right Editorial Column -->
    <g transform="translate(604, 0)">
      <circle cx="6" cy="42" r="3.8" fill="{rose}"/>
      <text x="18" y="46" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4" fill="{rose}">FLAGSHIP 02 · IOS &amp; WEB ARCADE</text>

      <text x="0" y="90" font-family="{SANS}" font-size="33" font-weight="800" letter-spacing="-1.0" fill="{t['ink']}">EUGENEICKS</text>

      <text x="0" y="122" font-family="{SANS}" font-size="14.5" fill="{t['sub']}">
        <tspan x="0" dy="0">Comedic urgent-care wave-survival</tspan>
        <tspan x="0" dy="22">game with 4 playable Pals, boss waves,</tspan>
        <tspan x="0" dy="22">daily shifts, and native Game Center.</tspan>
      </text>

      <!-- Spec pills -->
      <rect x="0" y="186" width="146" height="26" rx="7" fill="{rose}" fill-opacity="{t['pill_bg_op']}" stroke="{rose}" stroke-opacity="{t['pill_bd_op']}"/>
      <text x="73" y="203" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="600" fill="{rose}">Phaser 3.90 · SwiftUI</text>

      <rect x="154" y="186" width="136" height="26" rx="7" fill="{rose}" fill-opacity="{t['pill_bg_op']}" stroke="{rose}" stroke-opacity="{t['pill_bd_op']}"/>
      <text x="222" y="203" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="600" fill="{rose}">iPhone · iPad · Web</text>

      <!-- Primary CTA -->
      <rect x="0" y="232" width="170" height="38" rx="10" fill="{rose}"/>
      <text x="85" y="256" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="800" fill="#FFFFFF">Play Live Shift ↗</text>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 2. FEATURED PROJECT CARDS (ALL UNIFORM 440 x 430)
# ---------------------------------------------------------------------------
def build_card_shell(
    uid: str,
    theme: str,
    domain: str,
    eyebrow: str,
    title: str,
    line1: str,
    line2: str,
    pill: str,
    cta: str,
    preview_svg: str,
    use_fade: bool = True,
    extra_style: str = "",
) -> str:
    t = THEMES[theme]
    acc, acc2 = t["accents"][domain]
    w, h = 440, 430
    fade_c = t["fade_color"]
    fade_rect = f'<rect x="12" y="196" width="416" height="42" fill="url(#fade_{uid})"/>' if use_fade else ""
    style_block = f"  <style>{extra_style}</style>\n" if extra_style else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
{style_block}{base_defs(uid, w, h, 18, theme, acc, acc2, 360, 320)}
  <defs>
    <linearGradient id="fade_{uid}" x1="0" y1="196" x2="0" y2="240" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{fade_c}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{fade_c}" stop-opacity="0.92"/>
    </linearGradient>
    <clipPath id="vp_{uid}">
      <rect x="12" y="12" width="416" height="226" rx="12"/>
    </clipPath>
  </defs>
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topedge_{uid})"/>

    <!-- Top Showcase Viewport -->
    <g clip-path="url(#vp_{uid})">
      {preview_svg}
      {fade_rect}
    </g>
    <rect x="12.5" y="12.5" width="415" height="225" rx="12" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>

    <!-- Card Body -->
    <g>
      <circle cx="28" cy="264" r="3.5" fill="{acc}"/>
      <text x="39" y="268" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.3" fill="{acc}">{esc(eyebrow)}</text>

      <text x="24" y="302" font-family="{SANS}" font-size="25" font-weight="800" letter-spacing="-0.6" fill="{t['ink']}">{esc(title)}</text>

      <text x="24" y="330" font-family="{SANS}" font-size="14.5" fill="{t['sub']}">{esc(line1)}</text>
      <text x="24" y="351" font-family="{SANS}" font-size="14.5" fill="{t['sub']}">{esc(line2)}</text>

      <!-- Footer row -->
      <rect x="24" y="376" width="{max(122, len(pill)*7.8 + 26)}" height="30" rx="8" fill="{acc}" fill-opacity="{t['pill_bg_op']}" stroke="{acc}" stroke-opacity="{t['pill_bd_op']}"/>
      <text x="37" y="395" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{acc}">{esc(pill)}</text>

      <rect x="306" y="376" width="110" height="30" rx="8" fill="{t['btn_bg']}" fill-opacity="{t['btn_bg_op']}" stroke="{t['btn_bd']}" stroke-opacity="{t['btn_bd_op']}"/>
      <text x="361" y="395" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="700" fill="{t['ink']}">{esc(cta)}</text>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


def preview_world_simulator() -> str:
    """3-panel real live triptych + bottom continuous scale ruler."""
    c1 = b64_img("world-cell.jpg")
    c2 = b64_img("world-earth.jpg")
    c3 = b64_img("world-solar.jpg")
    return f"""
      <image x="12" y="12" width="138" height="226" preserveAspectRatio="xMidYMid slice" href="{c1}"/>
      <image x="151" y="12" width="138" height="226" preserveAspectRatio="xMidYMid slice" href="{c2}"/>
      <image x="290" y="12" width="138" height="226" preserveAspectRatio="xMidYMid slice" href="{c3}"/>
      <line x1="150.5" y1="12" x2="150.5" y2="238" stroke="#070B14" stroke-width="2"/>
      <line x1="289.5" y1="12" x2="289.5" y2="238" stroke="#070B14" stroke-width="2"/>

      <rect x="20" y="20" width="84" height="20" rx="6" fill="#070B14" fill-opacity="0.82" stroke="#10B981" stroke-opacity="0.65"/>
      <text x="62" y="33" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.7" fill="#34D399">63 µm CELL</text>

      <rect x="159" y="20" width="96" height="20" rx="6" fill="#070B14" fill-opacity="0.82" stroke="#F59E0B" stroke-opacity="0.65"/>
      <text x="207" y="33" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.7" fill="#FBBF24">PLANET EARTH</text>

      <rect x="298" y="20" width="90" height="20" rx="6" fill="#070B14" fill-opacity="0.82" stroke="#38BDF8" stroke-opacity="0.65"/>
      <text x="343" y="33" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.7" fill="#7DD3FC">11 AU ORBIT</text>

      <!-- Bottom continuous scale ruler bar -->
      <rect x="20" y="206" width="400" height="24" rx="7" fill="#070B14" fill-opacity="0.84" stroke="#FFFFFF" stroke-opacity="0.16"/>
      <line x1="36" y1="218" x2="404" y2="218" stroke="#34D399" stroke-opacity="0.35" stroke-width="1"/>
      <circle cx="48" cy="218" r="2.8" fill="#34D399"/>
      <text x="56" y="221" font-family="{MONO}" font-size="8.5" font-weight="700" fill="#E2E8F0">63 µm</text>
      <circle cx="136" cy="218" r="2.8" fill="#FBBF24"/>
      <text x="144" y="221" font-family="{MONO}" font-size="8.5" font-weight="700" fill="#E2E8F0">Brooklyn</text>
      <circle cx="242" cy="218" r="2.8" fill="#F59E0B"/>
      <text x="250" y="221" font-family="{MONO}" font-size="8.5" font-weight="700" fill="#E2E8F0">12,742 km</text>
      <circle cx="348" cy="218" r="2.8" fill="#38BDF8"/>
      <text x="356" y="221" font-family="{MONO}" font-size="8.5" font-weight="700" fill="#E2E8F0">11 AU</text>"""


def preview_eugeneicks() -> str:
    """Full-bleed vibrant App Store title showcase with frosted platform badge."""
    img = b64_img("eugeneicks-title.jpg")
    return f"""
      <image x="12" y="12" width="416" height="226" preserveAspectRatio="xMidYMid slice" href="{img}"/>
      <rect x="22" y="208" width="138" height="21" rx="6" fill="#070B14" fill-opacity="0.88" stroke="#FB7185" stroke-opacity="0.72"/>
      <circle cx="33" cy="218.5" r="3" fill="#FB7185"/>
      <text x="43" y="222" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.8" fill="#FDA4AF">IPHONE · IPAD · WEB</text>"""


def preview_hivetempo_ios(theme: str) -> str:
    """Real native SwiftUI iOS screenshot framed inside a titanium iPhone 16 Pro bezel."""
    img = b64_img("hivetempo-ios.jpg")
    t = THEMES[theme]
    amber, _ = t["accents"]["hive"]
    violet, _ = t["accents"]["web"]
    stage_bg = "#0B1222" if theme == "dark" else "#F1F5F9"
    pill_bg = "#111B33" if theme == "dark" else "#FFFFFF"
    bezel_stroke = "#475569" if theme == "dark" else "#334155"
    return f"""
      <defs>
        <clipPath id="ht_phone_{theme}"><rect x="206" y="24" width="198" height="216" rx="24"/></clipPath>
        <radialGradient id="ht_glow_{theme}" cx="305" cy="130" r="120" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="{amber}" stop-opacity="0.24"/>
          <stop offset="100%" stop-color="{amber}" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <rect x="12" y="12" width="416" height="226" fill="{stage_bg}"/>
      <rect x="12" y="12" width="416" height="226" fill="url(#ht_glow_{theme})"/>

      <!-- Left callout stack -->
      <text x="30" y="52" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{amber}">NATIVE SWIFTUI</text>
      <text x="30" y="78" font-family="{SANS}" font-size="18.5" font-weight="800" fill="{t['ink']}">Daily Tempo</text>
      <text x="30" y="99" font-family="{SANS}" font-size="12" fill="{t['sub']}">Plan, coach &amp; publish</text>
      <text x="30" y="115" font-family="{SANS}" font-size="12" fill="{t['sub']}">every channel on iOS.</text>
      <rect x="30" y="136" width="134" height="25" rx="7" fill="{pill_bg}" stroke="{amber}" stroke-opacity="0.45"/>
      <circle cx="43" cy="148.5" r="3" fill="#10B981"/>
      <text x="53" y="152" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{t['ink']}">OFFICIAL OAUTH</text>
      <rect x="30" y="169" width="134" height="25" rx="7" fill="{pill_bg}" stroke="{violet}" stroke-opacity="0.45"/>
      <circle cx="43" cy="181.5" r="3" fill="{violet}"/>
      <text x="53" y="185" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{t['ink']}">AI COACH LOOP</text>

      <!-- Right titanium iPhone 16 Pro bezel + Dynamic Island -->
      <rect x="200" y="18" width="210" height="228" rx="30" fill="#090D16" stroke="{bezel_stroke}" stroke-width="2.2"/>
      <rect x="202.5" y="20.5" width="205" height="223" rx="28" stroke="{amber}" stroke-opacity="0.38" stroke-width="1"/>
      <g clip-path="url(#ht_phone_{theme})">
        <image x="206" y="24" width="198" height="226" preserveAspectRatio="xMidYMin slice" href="{img}"/>
        <rect x="281" y="30" width="48" height="11" rx="5.5" fill="#090D16"/>
      </g>"""


def preview_hivemind_app(theme: str) -> str:
    """Real dark-mode HiveMind iPhone app UI framed inside a titanium iPhone 16 Pro bezel."""
    img = b64_img("hivemind-iphone-ui.jpg")
    t = THEMES[theme]
    amber, _ = t["accents"]["hive"]
    sky, _ = t["accents"]["ai"]
    emerald, _ = t["accents"]["world"]
    stage_bg = "#0B1222" if theme == "dark" else "#F1F5F9"
    pill_bg = "#111B33" if theme == "dark" else "#FFFFFF"
    bezel_stroke = "#475569" if theme == "dark" else "#334155"
    return f"""
      <defs>
        <clipPath id="hm_phone_{theme}"><rect x="206" y="24" width="198" height="216" rx="24"/></clipPath>
        <radialGradient id="hm_glow_{theme}" cx="305" cy="130" r="120" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="{sky}" stop-opacity="0.22"/>
          <stop offset="100%" stop-color="{sky}" stop-opacity="0"/>
        </radialGradient>
      </defs>
      <rect x="12" y="12" width="416" height="226" fill="{stage_bg}"/>
      <rect x="12" y="12" width="416" height="226" fill="url(#hm_glow_{theme})"/>

      <!-- Left model router pills -->
      <text x="30" y="48" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{amber}">ONE IPHONE SCREEN</text>
      <rect x="30" y="62" width="148" height="28" rx="8" fill="{pill_bg}" stroke="{amber}" stroke-opacity="0.5"/>
      <circle cx="44" cy="76" r="3.5" fill="{amber}"/>
      <text x="54" y="80" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{t['ink']}">Apple Intelligence</text>

      <rect x="30" y="98" width="148" height="28" rx="8" fill="{pill_bg}" stroke="{sky}" stroke-opacity="0.5"/>
      <circle cx="44" cy="112" r="3.5" fill="{sky}"/>
      <text x="54" y="116" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{t['ink']}">Claude &amp; ChatGPT</text>

      <rect x="30" y="134" width="148" height="28" rx="8" fill="{pill_bg}" stroke="{emerald}" stroke-opacity="0.5"/>
      <circle cx="44" cy="148" r="3.5" fill="{emerald}"/>
      <text x="54" y="152" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{t['ink']}">100% On-Device</text>

      <text x="30" y="188" font-family="{MONO}" font-size="9.5" fill="{t['muted']}">ZERO API MIDDLEMAN</text>

      <!-- Right titanium iPhone 16 Pro bezel + Dynamic Island -->
      <rect x="200" y="18" width="210" height="228" rx="30" fill="#090D16" stroke="{bezel_stroke}" stroke-width="2.2"/>
      <rect x="202.5" y="20.5" width="205" height="223" rx="28" stroke="{amber}" stroke-opacity="0.38" stroke-width="1"/>
      <g clip-path="url(#hm_phone_{theme})">
        <image x="206" y="24" width="198" height="226" preserveAspectRatio="xMidYMin slice" href="{img}"/>
        <rect x="281" y="30" width="48" height="11" rx="5.5" fill="#090D16"/>
      </g>"""


def preview_agent_builder(theme: str) -> str:
    """5-stage hatching creature evolution art inside a soft studio showcase frame."""
    img = b64_img("agent-builder-creatures.jpg")
    stage_bg = "#130F26" if theme == "dark" else "#F3EEFF"
    return f"""
      <defs>
        <clipPath id="ab_art_{theme}"><rect x="24" y="24" width="392" height="202" rx="12"/></clipPath>
      </defs>
      <rect x="12" y="12" width="416" height="226" fill="{stage_bg}"/>
      <rect x="23" y="23" width="394" height="204" rx="13" fill="#FAF7FF" stroke="#A78BFA" stroke-opacity="0.45" stroke-width="1.2"/>
      <g clip-path="url(#ab_art_{theme})">
        <image x="28" y="34" width="384" height="186" preserveAspectRatio="xMidYMid meet" href="{img}"/>
      </g>
      <rect x="32" y="32" width="114" height="20" rx="6" fill="#1E1B4B" fill-opacity="0.90" stroke="#A78BFA" stroke-opacity="0.65"/>
      <text x="89" y="45" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.8" fill="#E9D5FF">HATCH &amp; EVOLVE</text>
      <rect x="332" y="32" width="76" height="20" rx="6" fill="#1E1B4B" fill-opacity="0.84" stroke="#C4B5FD" stroke-opacity="0.5"/>
      <text x="370" y="45" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" fill="#DDD6FE">5 STAGES</text>"""


def preview_auto_ai_gen(theme: str) -> str:
    """Crisp macOS terminal with animated cursor & autonomous multi-model PR pipeline."""
    t = THEMES[theme]
    sky, _ = t["accents"]["ai"]
    emerald, _ = t["accents"]["world"]
    amber, _ = t["accents"]["hive"]
    violet, _ = t["accents"]["web"]
    term_bg = "#0A0F1D"
    return f"""
      <rect x="12" y="12" width="416" height="226" fill="{term_bg}"/>
      <!-- macOS window bar -->
      <rect x="12" y="12" width="416" height="28" fill="#11192E"/>
      <circle cx="28" cy="26" r="4.5" fill="#EF4444"/>
      <circle cx="42" cy="26" r="4.5" fill="#F59E0B"/>
      <circle cx="56" cy="26" r="4.5" fill="#10B981"/>
      <text x="220" y="30" text-anchor="middle" font-family="{MONO}" font-size="10" fill="#94A3B8">auto-ai-gen · control-plane</text>

      <!-- Terminal log lines -->
      <text x="26" y="64" font-family="{MONO}" font-size="11" fill="{sky}">[plan]</text>
      <text x="86" y="64" font-family="{MONO}" font-size="11" fill="#E2E8F0">Scoped task → 3 atomic file edits</text>

      <text x="26" y="88" font-family="{MONO}" font-size="11" fill="{violet}">[write]</text>
      <text x="86" y="88" font-family="{MONO}" font-size="11" fill="#E2E8F0">Claude branch patch (+142 / -28)</text>

      <text x="26" y="112" font-family="{MONO}" font-size="11" fill="{amber}">[review]</text>
      <text x="86" y="112" font-family="{MONO}" font-size="11" fill="#E2E8F0">Cross-model audit (OpenAI) · 0 P1</text>

      <text x="26" y="136" font-family="{MONO}" font-size="11" fill="{emerald}">[tests]</text>
      <text x="86" y="136" font-family="{MONO}" font-size="11" fill="#34D399">42 / 42 unit &amp; E2E checks passed</text>

      <rect x="26" y="154" width="388" height="34" rx="8" fill="#10B981" fill-opacity="0.14" stroke="#10B981" stroke-opacity="0.5"/>
      <text x="40" y="175" font-family="{MONO}" font-size="11.5" font-weight="700" fill="#34D399">✓ PR #48 opened &amp; verified</text>
      <rect class="blink_cur" x="242" y="164" width="7" height="14" rx="1.5" fill="#34D399"/>

      <!-- Pipeline status strip -->
      <rect x="26" y="198" width="90" height="22" rx="6" fill="#38BDF8" fill-opacity="0.12" stroke="#38BDF8" stroke-opacity="0.4"/>
      <text x="71" y="212" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" fill="#7DD3FC">PLAN ✓</text>
      <rect x="125" y="198" width="90" height="22" rx="6" fill="#A78BFA" fill-opacity="0.12" stroke="#A78BFA" stroke-opacity="0.4"/>
      <text x="170" y="212" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" fill="#C4B5FD">WRITE ✓</text>
      <rect x="224" y="198" width="90" height="22" rx="6" fill="#F59E0B" fill-opacity="0.12" stroke="#F59E0B" stroke-opacity="0.4"/>
      <text x="269" y="212" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" fill="#FBBF24">AUDIT ✓</text>
      <rect x="323" y="198" width="91" height="22" rx="6" fill="#10B981" fill-opacity="0.14" stroke="#10B981" stroke-opacity="0.5"/>
      <text x="368" y="212" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" fill="#34D399">MERGE ✓</text>"""


def preview_hive_design(theme: str) -> str:
    t = THEMES[theme]
    amber, _ = t["accents"]["hive"]
    violet, _ = t["accents"]["web"]
    emerald, _ = t["accents"]["world"]
    sky, _ = t["accents"]["ai"]
    canvas = "#0B1222" if theme == "dark" else "#F1F5F9"
    card = "#111B33" if theme == "dark" else "#FFFFFF"
    bd = "#FFFFFF" if theme == "dark" else "#0F172A"
    return f"""
      <rect x="12" y="12" width="416" height="226" fill="{canvas}"/>
      <rect x="26" y="26" width="184" height="114" rx="12" fill="{card}" stroke="{bd}" stroke-opacity="0.12"/>
      <text x="42" y="48" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{amber}">TYPOGRAPHY · LOOK A</text>
      <text x="42" y="96" font-family="{SANS}" font-size="42" font-weight="800" letter-spacing="-1.2" fill="{t['ink']}">Aa</text>
      <text x="108" y="76" font-family="{SANS}" font-size="13" font-weight="700" fill="{t['ink']}">Avenir Next</text>
      <text x="108" y="94" font-family="{SANS}" font-size="11" fill="{t['muted']}">Dynamic Type</text>
      <text x="42" y="124" font-family="{MONO}" font-size="10" fill="{t['muted']}">iOS · macOS · Dark &amp; Light</text>
      <rect x="222" y="26" width="192" height="114" rx="12" fill="{card}" stroke="{bd}" stroke-opacity="0.12"/>
      <text x="236" y="48" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{t['muted']}">SEMANTIC TOKENS</text>
      <rect x="236" y="60" width="36" height="36" rx="8" fill="{amber}"/>
      <rect x="280" y="60" width="36" height="36" rx="8" fill="{violet}"/>
      <rect x="324" y="60" width="36" height="36" rx="8" fill="{emerald}"/>
      <rect x="368" y="60" width="36" height="36" rx="8" fill="{sky}"/>
      <rect x="26" y="152" width="388" height="58" rx="12" fill="{card}" stroke="{bd}" stroke-opacity="0.12"/>
      <rect x="40" y="167" width="94" height="28" rx="8" fill="{amber}"/>
      <text x="87" y="185" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="#090D16">Primary CTA</text>
      <rect x="146" y="167" width="100" height="28" rx="8" fill="{violet}" fill-opacity="0.18" stroke="{violet}" stroke-opacity="0.6"/>
      <text x="196" y="185" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="700" fill="{violet}">Slide Tile</text>
      <rect x="258" y="167" width="142" height="28" rx="14" fill="{t['bg0']}" stroke="{bd}" stroke-opacity="0.15"/>
      <circle cx="274" cy="181" r="5" fill="{emerald}"/>
      <text x="288" y="185" font-family="{MONO}" font-size="10" fill="{t['sub']}">WCAG AA Verified</text>"""


def preview_hive_kit(theme: str) -> str:
    t = THEMES[theme]
    amber, _ = t["accents"]["hive"]
    sky, _ = t["accents"]["ai"]
    emerald, _ = t["accents"]["world"]
    canvas = "#0B1222" if theme == "dark" else "#F1F5F9"
    card = "#111B33" if theme == "dark" else "#FFFFFF"
    return f"""
      <rect x="12" y="12" width="416" height="226" fill="{canvas}"/>
      <path d="M 118 74 C 154 74, 158 118, 178 118" stroke="{amber}" stroke-width="1.8" stroke-opacity="0.75" fill="none"/>
      <path d="M 118 164 C 154 164, 158 118, 178 118" stroke="{sky}" stroke-width="1.8" stroke-opacity="0.75" fill="none"/>
      <path d="M 262 118 C 282 118, 286 74, 322 74" stroke="{emerald}" stroke-width="1.8" stroke-opacity="0.75" fill="none"/>
      <path d="M 262 118 C 282 118, 286 164, 322 164" stroke="{amber}" stroke-width="1.8" stroke-opacity="0.75" fill="none"/>
      <rect x="30" y="50" width="88" height="48" rx="11" fill="{card}" stroke="{amber}" stroke-opacity="0.5"/>
      <text x="74" y="71" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{t['ink']}">Keychain</text>
      <text x="74" y="87" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{amber}">SINGLE SIGN-IN</text>
      <rect x="30" y="140" width="88" height="48" rx="11" fill="{card}" stroke="{sky}" stroke-opacity="0.5"/>
      <text x="74" y="161" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{t['ink']}">iCloud</text>
      <text x="74" y="177" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{sky}">LIVE SYNC</text>
      <rect x="178" y="86" width="84" height="64" rx="14" fill="{amber}" fill-opacity="0.16" stroke="{amber}" stroke-width="1.8"/>
      <text x="220" y="114" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="800" fill="{t['ink']}">HiveKit</text>
      <text x="220" y="133" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{amber}">SWIFT PKG</text>
      <rect x="322" y="50" width="88" height="48" rx="11" fill="{card}" stroke="{emerald}" stroke-opacity="0.5"/>
      <text x="366" y="71" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{t['ink']}">iPhone</text>
      <text x="366" y="87" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{emerald}">HIVE APPS</text>
      <rect x="322" y="140" width="88" height="48" rx="11" fill="{card}" stroke="{amber}" stroke-opacity="0.5"/>
      <text x="366" y="161" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{t['ink']}">Mac</text>
      <text x="366" y="177" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{amber}">SHARED CORE</text>"""


# ---------------------------------------------------------------------------
# 3. ARCHITECTURE DIAGRAM — ANIMATED FLOW CONNECTORS (920 x 416)
# ---------------------------------------------------------------------------
def build_architecture(theme: str) -> str:
    t = THEMES[theme]
    amber, _ = t["accents"]["hive"]
    emerald, _ = t["accents"]["world"]
    sky, _ = t["accents"]["ai"]
    rose, _ = t["accents"]["arcade"]
    violet, _ = t["accents"]["web"]
    uid = f"arch_{theme}"
    w, h = 920, 416
    zone_bg = "#0C1426" if theme == "dark" else "#FFFFFF"
    node_bg = "#0F1A30" if theme == "dark" else "#F8FAFC"

    def node(x: int, y: int, nw: int, nh: int, col: str, title: str, sub: str, badge: str = "") -> str:
        b_svg = ""
        if badge:
            bw = len(badge) * 6.4 + 14
            b_svg = (
                f'<rect x="{x+nw-bw-12:.0f}" y="{y+10}" width="{bw:.0f}" height="18" rx="5" '
                f'fill="{col}" fill-opacity="{t["pill_bg_op"]}" stroke="{col}" stroke-opacity="{t["pill_bd_op"]}"/>'
                f'<text x="{x+nw-bw/2-12:.0f}" y="{y+22}" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" fill="{col}">{esc(badge)}</text>'
            )
        return f"""
    <g>
      <rect x="{x}" y="{y}" width="{nw}" height="{nh}" rx="12" fill="{node_bg}" stroke="{col}" stroke-opacity="0.45" stroke-width="1.3"/>
      <rect x="{x}" y="{y+9}" width="3.5" height="{nh-18}" rx="1.75" fill="{col}"/>
      <text x="{x+15}" y="{y+25}" font-family="{SANS}" font-size="14" font-weight="800" fill="{t['ink']}">{esc(title)}</text>
      <text x="{x+15}" y="{y+44}" font-family="{SANS}" font-size="11" fill="{t['muted']}">{esc(sub)}</text>
      {b_svg}
    </g>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
  <style>
    @keyframes archflow_{uid} {{
      from {{ stroke-dashoffset: 28; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    .archflow_{uid} {{ animation: archflow_{uid} 2.4s linear infinite; }}
  </style>
{base_defs(uid, w, h, 20, theme, amber, sky, 460, 208)}
  <defs>
    <marker id="arr_amber_{theme}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 1 1 L 8 5 L 1 9 z" fill="{amber}"/>
    </marker>
    <marker id="arr_sky_{theme}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 1 1 L 8 5 L 1 9 z" fill="{sky}"/>
    </marker>
  </defs>
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#dots_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topedge_{uid})"/>

    <!-- Zone 1: Hive Apple Apps (Left) -->
    <rect x="24" y="24" width="424" height="368" rx="16" fill="{zone_bg}" fill-opacity="0.72" stroke="{amber}" stroke-opacity="0.32"/>
    <circle cx="44" cy="46" r="3.5" fill="{amber}"/>
    <text x="55" y="50" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{amber}">HIVE APPLE ECOSYSTEM · 6 NATIVE APPS</text>

    {node(42, 66, 388, 58, amber, "HiveMind AI / HiveTempo", "Daily planner, OAuth studio & 3D MiniMe", "IOS · MAC")}
    {node(42, 132, 388, 58, amber, "HiveBeat · Score · Rounds · World", "Tuner, repo scorecard, clinical & SceneKit", "4 APPS")}
    {node(42, 198, 388, 58, amber, "HiveMind App", "iPhone PWA + Shortcut for Apple, Claude & GPT", "FREE WEB")}

    <path class="archflow_{uid}" d="M 134 308 L 134 261" stroke="{amber}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arr_amber_{theme})"/>
    <path class="archflow_{uid}" d="M 336 308 L 336 261" stroke="{amber}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arr_amber_{theme})"/>
    <rect x="164" y="273" width="144" height="20" rx="10" fill="{t['bg0']}" stroke="{amber}" stroke-opacity="0.45"/>
    <text x="236" y="286" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.8" fill="{amber}">POWERS ALL 6 APPS</text>

    {node(42, 310, 186, 66, amber, "HiveDesign", "Shared Look A UI & tokens")}
    {node(244, 310, 186, 66, amber, "HiveKit", "Keychain & CloudKit core")}

    <!-- Zone 2: 3D Worlds, Games & Web (Top Right) -->
    <rect x="472" y="24" width="424" height="178" rx="16" fill="{zone_bg}" fill-opacity="0.72" stroke="{emerald}" stroke-opacity="0.32"/>
    <circle cx="492" cy="46" r="3.5" fill="{emerald}"/>
    <text x="503" y="50" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{emerald}">3D WORLDS, GAMES &amp; INTERACTIVE WEB</text>

    {node(490, 66, 189, 56, emerald, "World Simulator", "63 µm Cell → 11 AU Orbit")}
    {node(689, 66, 189, 56, emerald, "LocalTripo3D", "Blender 5.3 · MCP · .GLB")}
    {node(490, 130, 189, 56, rose, "EUGENEICKS", "iOS & Web Arcade Game")}
    {node(689, 130, 189, 56, violet, "Plane Sim · Agents", "Canvas Sim & Workers")}

    <!-- Zone 3: 5-AI Local Control Plane (Bottom Right) -->
    <rect x="472" y="240" width="424" height="152" rx="16" fill="{zone_bg}" fill-opacity="0.72" stroke="{sky}" stroke-opacity="0.32"/>
    <circle cx="492" cy="262" r="3.5" fill="{sky}"/>
    <text x="503" y="266" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{sky}">5-AI LOCAL CONTROL PLANE · $0 API</text>

    {node(490, 286, 122, 86, sky, "Auto AI Gen", "5-AI · 3-Lane")}
    {node(623, 286, 122, 86, sky, "Local Trainer", "Apple MLX")}
    {node(756, 286, 122, 86, sky, "Weekly Check", "Mac audit")}

    <path class="archflow_{uid}" d="M 684 240 L 684 207" stroke="{sky}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arr_sky_{theme})"/>
    <path class="archflow_{uid}" d="M 472 316 C 458 316, 460 198, 452 198" stroke="{sky}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arr_sky_{theme})"/>
    <rect x="598" y="211" width="172" height="20" rx="10" fill="{t['bg0']}" stroke="{sky}" stroke-opacity="0.45"/>
    <text x="684" y="224" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.8" fill="{sky}">BUILDS, TESTS &amp; AUDITS</text>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 4. MINI TOOL & PACKAGE CARDS (440 x 126)
# ---------------------------------------------------------------------------
def build_mini_card(slug: str, theme: str, domain: str, eyebrow: str, title: str, desc: str, icon_svg: str) -> str:
    t = THEMES[theme]
    acc, acc2 = t["accents"][domain]
    uid = f"mini_{slug}_{theme}"
    w, h = 440, 126
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
{base_defs(uid, w, h, 16, theme, acc, acc2, 380, 63)}
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2" fill="url(#topedge_{uid})"/>

    <rect x="20" y="29" width="64" height="68" rx="14" fill="{acc}" fill-opacity="{t['pill_bg_op']}" stroke="{acc}" stroke-opacity="{t['pill_bd_op']}"/>
    <g transform="translate(52, 63)">{icon_svg}</g>

    <text x="100" y="42" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.3" fill="{acc}">{esc(eyebrow)}</text>
    <text x="100" y="70" font-family="{SANS}" font-size="21" font-weight="800" letter-spacing="-0.4" fill="{t['ink']}">{esc(title)}</text>
    <text x="100" y="94" font-family="{SANS}" font-size="13.5" fill="{t['sub']}">{esc(desc)}</text>

    <rect x="386" y="46" width="34" height="34" rx="10" fill="{t['btn_bg']}" fill-opacity="{t['btn_bg_op']}" stroke="{t['btn_bd']}" stroke-opacity="{t['btn_bd_op']}"/>
    <text x="403" y="68" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="700" fill="{t['ink']}">↗</text>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 5. REPO HERO BANNERS (920 x 256)
# ---------------------------------------------------------------------------
def build_repo_banner(slug: str, theme: str, domain: str, eyebrow: str, title: str, subtitle: str, pill: str, motif_svg: str) -> str:
    t = THEMES[theme]
    acc, acc2 = t["accents"][domain]
    uid = f"ban_{slug}_{theme}"
    w, h = 920, 256
    pill_w = max(140, len(pill) * 7.6 + 34)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
{base_defs(uid, w, h, 20, theme, acc, acc2, 740, 128)}
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#dots_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topedge_{uid})"/>

    <circle cx="52" cy="48" r="4" fill="{acc}"/>
    <text x="65" y="52" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.6" fill="{acc}">{esc(eyebrow)}</text>
    <text x="48" y="112" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="-1.2" fill="{t['ink']}">{esc(title)}</text>
    <text x="48" y="148" font-family="{SANS}" font-size="17" fill="{t['sub']}">{esc(subtitle)}</text>

    <rect x="48" y="186" width="{pill_w:.0f}" height="32" rx="9" fill="{acc}" fill-opacity="{t['pill_bg_op']}" stroke="{acc}" stroke-opacity="{t['pill_bd_op']}"/>
    <text x="65" y="206" font-family="{MONO}" font-size="12" font-weight="600" fill="{acc}">{esc(pill)}</text>

    <g transform="translate(652, 34)">
      <rect x="0" y="0" width="224" height="188" rx="16" fill="{t['surface']}" fill-opacity="{t['surface_op']}" stroke="{acc}" stroke-opacity="0.34"/>
      {motif_svg}
    </g>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 6. WORKFLOW DIAGRAMS WITH REAL FLOW ARROWS (920 x 278)
# ---------------------------------------------------------------------------
def build_workflow_diagram(slug: str, theme: str, domain: str, header: str, steps: list[tuple[str, str, str]]) -> str:
    t = THEMES[theme]
    acc, acc2 = t["accents"][domain]
    uid = f"wf_{slug}_{theme}"
    w, h = 920, 278
    card_bg = "#0E172A" if theme == "dark" else "#FFFFFF"
    coords = [(28, 60), (476, 60), (28, 166), (476, 166)]
    cards_svg = []
    for idx, ((x, y), (tag, title, desc)) in enumerate(zip(coords, steps)):
        col = acc if idx % 2 == 0 else acc2
        cards_svg.append(f"""
    <g>
      <rect x="{x}" y="{y}" width="416" height="86" rx="14" fill="{card_bg}" fill-opacity="{t['surface_op']}" stroke="{col}" stroke-opacity="0.42" stroke-width="1.3"/>
      <rect x="{x+14}" y="{y+16}" width="32" height="32" rx="9" fill="{col}" fill-opacity="{t['pill_bg_op']}" stroke="{col}" stroke-opacity="{t['pill_bd_op']}"/>
      <text x="{x+30}" y="{y+37}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="800" fill="{col}">0{idx+1}</text>
      <text x="{x+58}" y="{y+26}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="{col}">{esc(tag)}</text>
      <text x="{x+58}" y="{y+50}" font-family="{SANS}" font-size="17.5" font-weight="800" fill="{t['ink']}">{esc(title)}</text>
      <text x="{x+58}" y="{y+71}" font-family="{SANS}" font-size="13" fill="{t['sub']}">{esc(desc)}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
{base_defs(uid, w, h, 18, theme, acc, acc2, 740, 140)}
  <defs>
    <marker id="wfarr_{uid}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 1 1 L 8 5 L 1 9 z" fill="{acc}"/>
    </marker>
  </defs>
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#dots_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2" fill="url(#topedge_{uid})"/>

    <circle cx="38" cy="34" r="3.5" fill="{acc}"/>
    <text x="50" y="38" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.5" fill="{acc}">{esc(header)}</text>

    <line x1="444" y1="103" x2="470" y2="103" stroke="{acc}" stroke-width="1.8" marker-end="url(#wfarr_{uid})"/>
    <path d="M 684 146 L 684 156 L 236 156 L 236 162" stroke="{acc}" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="4 3" fill="none" marker-end="url(#wfarr_{uid})"/>
    <line x1="444" y1="209" x2="470" y2="209" stroke="{acc}" stroke-width="1.8" marker-end="url(#wfarr_{uid})"/>

    {''.join(cards_svg)}
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


def build_divider(theme: str) -> str:
    t = THEMES[theme]
    amber, _ = t["accents"]["hive"]
    sky, _ = t["accents"]["ai"]
    uid = f"div_{theme}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="24" viewBox="0 0 920 24" fill="none">
  <defs>
    <linearGradient id="{uid}" x1="0" y1="12" x2="920" y2="12" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{amber}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{amber}" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="{t['ink']}" stop-opacity="0.30"/>
      <stop offset="70%" stop-color="{sky}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{sky}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <line x1="20" y1="12" x2="900" y2="12" stroke="url(#{uid})" stroke-width="1.5"/>
  <rect x="456" y="8" width="8" height="8" rx="1.5" transform="rotate(45 460 12)" fill="{amber}" fill-opacity="0.85"/>
</svg>"""


def banner_motif(slug: str, theme: str, domain: str) -> str:
    t = THEMES[theme]
    acc, acc2 = t["accents"][domain]
    if slug == "world-simulator":
        return f"""
      <g transform="translate(112, 90)">
        <circle cx="0" cy="0" r="46" fill="{acc}" fill-opacity="0.10" stroke="{acc}" stroke-width="2"/>
        <ellipse cx="0" cy="0" rx="46" ry="16" fill="none" stroke="{acc}" stroke-opacity="0.55" stroke-width="1.2"/>
        <ellipse cx="0" cy="0" rx="20" ry="46" fill="none" stroke="{acc}" stroke-opacity="0.40" stroke-width="1.2"/>
        <ellipse cx="0" cy="0" rx="66" ry="21" fill="none" stroke="{acc2}" stroke-width="1.5" stroke-dasharray="4 4" transform="rotate(-22)"/>
        <circle cx="54" cy="-22" r="5" fill="{acc2}"/>
        <rect x="-28" y="-12" width="56" height="24" rx="7" fill="{t['bg0']}" stroke="{acc}" stroke-width="1.4"/>
        <text x="0" y="4" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="800" fill="{acc}">63µm</text>
      </g>
      <text x="112" y="168" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">CELL · EARTH · SOLAR</text>"""
    if slug == "eugeneicks":
        return f"""
      <g transform="translate(22, 26)">
        <rect x="0" y="0" width="180" height="36" rx="9" fill="{acc}" fill-opacity="0.16" stroke="{acc}" stroke-opacity="0.6"/>
        <text x="90" y="23" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="800" fill="{acc}">START SHIFT →</text>
        <rect x="0" y="48" width="84" height="38" rx="8" fill="{t['bg0']}" stroke="#10B981" stroke-opacity="0.5"/>
        <text x="42" y="71" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="#10B981">SPRAY 70%</text>
        <rect x="96" y="48" width="84" height="38" rx="8" fill="{t['bg0']}" stroke="#F59E0B" stroke-opacity="0.5"/>
        <text x="138" y="71" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="#F59E0B">BOSS WAVE</text>
        <rect x="0" y="96" width="180" height="28" rx="8" fill="{t['bg0']}" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
        <text x="90" y="114" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{t['sub']}">PHASER · SWIFTUI · WEB</text>
      </g>
      <text x="112" y="168" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">URGENT-CARE ARCADE</text>"""
    if slug == "hivemind-app":
        return f"""
      <g transform="translate(16, 22)">
        <rect x="8" y="8" width="60" height="28" rx="7" fill="{acc}" fill-opacity="0.16" stroke="{acc}" stroke-opacity="0.6"/>
        <text x="38" y="26" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{acc}">APPLE</text>
        <rect x="8" y="48" width="60" height="28" rx="7" fill="{acc}" fill-opacity="0.16" stroke="{acc}" stroke-opacity="0.6"/>
        <text x="38" y="66" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{acc}">CLAUDE</text>
        <rect x="8" y="88" width="60" height="28" rx="7" fill="{acc}" fill-opacity="0.16" stroke="{acc}" stroke-opacity="0.6"/>
        <text x="38" y="106" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{acc}">GPT</text>
        <path d="M 68 22 C 98 22, 98 62, 122 62" stroke="{acc}" stroke-width="1.6" fill="none"/>
        <path d="M 68 62 L 122 62" stroke="{acc}" stroke-width="1.6" fill="none"/>
        <path d="M 68 102 C 98 102, 98 62, 122 62" stroke="{acc}" stroke-width="1.6" fill="none"/>
        <rect x="122" y="28" width="60" height="68" rx="12" fill="{t['bg0']}" stroke="{acc}" stroke-width="1.8"/>
        <text x="152" y="60" text-anchor="middle" font-family="{SANS}" font-size="11.5" font-weight="800" fill="{t['ink']}">1 Screen</text>
        <text x="152" y="76" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{acc}">iOS</text>
      </g>
      <text x="112" y="168" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">SAFARI + SHORTCUT</text>"""
    if slug == "hivetempo-site":
        return f"""
      <g transform="translate(22, 24)">
        <rect x="0" y="0" width="180" height="32" rx="8" fill="{acc}" fill-opacity="0.15" stroke="{acc}" stroke-opacity="0.5"/>
        <circle cx="16" cy="16" r="4" fill="#10B981"/>
        <text x="28" y="20" font-family="{MONO}" font-size="10" font-weight="700" fill="{t['ink']}">STUDIO QUEUE · LIVE</text>
        <rect x="0" y="44" width="84" height="36" rx="8" fill="{t['bg0']}" stroke="{acc}" stroke-opacity="0.4"/>
        <text x="42" y="66" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{acc}">YOUTUBE</text>
        <rect x="96" y="44" width="84" height="36" rx="8" fill="{t['bg0']}" stroke="{acc}" stroke-opacity="0.4"/>
        <text x="138" y="66" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{acc}">IG · TIKTOK</text>
        <rect x="0" y="90" width="180" height="30" rx="8" fill="{t['bg0']}" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
        <text x="90" y="109" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{t['sub']}">AI COACH · OFFICIAL OAUTH</text>
      </g>
      <text x="112" y="168" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">IPHONE PUBLISHING</text>"""
    if slug == "agent-builder":
        return f"""
      <g transform="translate(112, 84)">
        <ellipse cx="0" cy="4" rx="34" ry="44" fill="{acc}" fill-opacity="0.14" stroke="{acc}" stroke-width="2"/>
        <path d="M -22 -4 L -8 -14 L 4 -2 L 18 -14 L 28 -4" stroke="{acc2}" stroke-width="2" fill="none"/>
        <circle cx="-10" cy="12" r="4" fill="{acc2}"/>
        <circle cx="10" cy="12" r="4" fill="{acc2}"/>
        <path d="M -7 24 Q 0 30 7 24" stroke="{acc2}" stroke-width="2" stroke-linecap="round" fill="none"/>
      </g>
      <text x="112" y="166" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{acc}">~10 MIN · NO CODE</text>"""
    if slug == "hive-design":
        return f"""
      <g transform="translate(22, 24)">
        <text x="10" y="54" font-family="{SANS}" font-size="48" font-weight="800" fill="{t['ink']}">Aa</text>
        <text x="86" y="34" font-family="{SANS}" font-size="13" font-weight="700" fill="{t['ink']}">Avenir Next</text>
        <text x="86" y="52" font-family="{MONO}" font-size="9.5" fill="{acc}">LOOK A SYSTEM</text>
        <rect x="8" y="76" width="36" height="32" rx="7" fill="{acc}"/>
        <rect x="52" y="76" width="36" height="32" rx="7" fill="#A78BFA"/>
        <rect x="96" y="76" width="36" height="32" rx="7" fill="#10B981"/>
        <rect x="140" y="76" width="36" height="32" rx="7" fill="#38BDF8"/>
      </g>
      <text x="112" y="166" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">DARK &amp; LIGHT TOKENS</text>"""
    if slug == "hive-kit":
        return f"""
      <g transform="translate(112, 86)">
        <polygon points="0,-42 38,-21 38,21 0,42 -38,21 -38,-21" fill="{acc}" fill-opacity="0.14" stroke="{acc}" stroke-width="2"/>
        <polygon points="0,-24 22,-12 22,12 0,24 -22,12 -22,-12" fill="{t['bg0']}" stroke="{acc2}" stroke-width="1.4"/>
        <circle cx="0" cy="0" r="6" fill="{acc}"/>
      </g>
      <text x="112" y="166" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">SYNC · AUTH · STORAGE</text>"""
    if slug == "auto-ai-gen":
        return f"""
      <g transform="translate(20, 32)">
        <rect x="0" y="0" width="84" height="36" rx="8" fill="{acc}" fill-opacity="0.14" stroke="{acc}" stroke-opacity="0.5"/>
        <text x="42" y="22" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{acc}">01 PLAN</text>
        <rect x="100" y="0" width="84" height="36" rx="8" fill="{acc}" fill-opacity="0.14" stroke="{acc}" stroke-opacity="0.5"/>
        <text x="142" y="22" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{acc}">02 WRITE</text>
        <rect x="0" y="54" width="84" height="36" rx="8" fill="#10B981" fill-opacity="0.14" stroke="#10B981" stroke-opacity="0.5"/>
        <text x="42" y="76" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="#10B981">03 CHECK</text>
        <rect x="100" y="54" width="84" height="36" rx="8" fill="#10B981" fill-opacity="0.14" stroke="#10B981" stroke-opacity="0.5"/>
        <text x="142" y="76" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="#10B981">04 SHIP</text>
      </g>
      <text x="112" y="166" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">SAFE AI CODING LOOP</text>"""
    if slug == "local-trainer":
        return f"""
      <g transform="translate(112, 84)">
        <rect x="-38" y="-38" width="76" height="76" rx="14" fill="{acc}" fill-opacity="0.14" stroke="{acc}" stroke-width="2"/>
        <rect x="-20" y="-20" width="40" height="40" rx="8" fill="{t['bg0']}" stroke="{acc2}" stroke-width="1.4"/>
        <text x="0" y="5" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="800" fill="{acc}">$0</text>
        <line x1="-50" y1="-16" x2="-38" y2="-16" stroke="{acc}" stroke-width="2"/>
        <line x1="-50" y1="0" x2="-38" y2="0" stroke="{acc}" stroke-width="2"/>
        <line x1="-50" y1="16" x2="-38" y2="16" stroke="{acc}" stroke-width="2"/>
        <line x1="38" y1="-16" x2="50" y2="-16" stroke="{acc}" stroke-width="2"/>
        <line x1="38" y1="0" x2="50" y2="0" stroke="{acc}" stroke-width="2"/>
        <line x1="38" y1="16" x2="50" y2="16" stroke="{acc}" stroke-width="2"/>
      </g>
      <text x="112" y="166" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">APPLE SILICON · MLX</text>"""
    if slug == "weekly-cleanup":
        return f"""
      <g transform="translate(22, 24)">
        <rect x="0" y="0" width="180" height="32" rx="8" fill="{t['bg0']}" stroke="#10B981" stroke-opacity="0.45"/>
        <text x="14" y="20" font-family="{MONO}" font-size="10" font-weight="700" fill="{t['ink']}">BACKUPS</text>
        <text x="166" y="20" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="800" fill="#10B981">PASS</text>
        <rect x="0" y="42" width="180" height="32" rx="8" fill="{t['bg0']}" stroke="#10B981" stroke-opacity="0.45"/>
        <text x="14" y="62" font-family="{MONO}" font-size="10" font-weight="700" fill="{t['ink']}">SECRETS</text>
        <text x="166" y="62" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="800" fill="#10B981">PASS</text>
        <rect x="0" y="84" width="180" height="32" rx="8" fill="{t['bg0']}" stroke="{acc}" stroke-opacity="0.45"/>
        <text x="14" y="104" font-family="{MONO}" font-size="10" font-weight="700" fill="{t['ink']}">STORAGE</text>
        <text x="166" y="104" text-anchor="end" font-family="{MONO}" font-size="10" font-weight="800" fill="{acc}">CLEAN</text>
      </g>
      <text x="112" y="166" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">1-MINUTE MAC AUDIT</text>"""
    return f"""
      <g transform="translate(112, 86)">
        <circle cx="0" cy="0" r="38" fill="{acc}" fill-opacity="0.14" stroke="{acc}" stroke-width="2"/>
        <circle cx="0" cy="0" r="18" fill="{t['bg0']}" stroke="{acc2}" stroke-width="1.5"/>
        <circle cx="0" cy="0" r="5" fill="{acc}"/>
      </g>
      <text x="112" y="166" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">NOAH DABNEY</text>"""


def main() -> None:
    for theme in ("dark", "light"):
        t = THEMES[theme]
        write_svg(f"profile-{theme}.svg", build_profile_hero(theme))
        write_svg(f"cards/world-simulator-wide-{theme}.svg", build_flagship_world_wide(theme))
        write_svg(f"cards/eugeneicks-wide-{theme}.svg", build_flagship_eugeneicks_wide(theme))
        write_svg(f"architecture-{theme}.svg", build_architecture(theme))
        write_svg(f"dividers/rule-{theme}.svg", build_divider(theme))

        blink_css = (
            "@keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } } "
            ".blink_cur { animation: blink 1.1s steps(1, end) infinite; }"
        )

        # Featured Cards (all uniform 440x430) — top 6 showcase Noah's best work!
        cards = [
            (
                "world-simulator", "world", "LIVE 3D WORLD · RUST / WASM", "World Simulator",
                "Zoom continuously from a 63 µm human", "cell to Planet Earth and the solar system.",
                "Play in Browser", "Play Live ↗", preview_world_simulator(), False, "",
            ),
            (
                "eugeneicks", "arcade", "LIVE ARCADE GAME · IOS & WEB", "EUGENEICKS",
                "Comedic urgent-care wave-survival game", "for iPhone, iPad, and the web.",
                "TypeScript · Phaser", "Play Live ↗", preview_eugeneicks(), True, "",
            ),
            (
                "hivetempo-site", "hive", "NATIVE IOS STUDIO", "HiveTempo Studio",
                "One iPhone studio to plan, coach, and", "publish every social channel you run.",
                "SwiftUI · iOS", "Visit Site ↗", preview_hivetempo_ios(theme), False, "",
            ),
            (
                "hivemind-app", "hive", "IPHONE WEB APP · FREE", "HiveMind",
                "Ask Apple Intelligence, Claude, and", "ChatGPT from one private iPhone screen.",
                "Safari + Shortcut", "Try Live ↗", preview_hivemind_app(theme), False, "",
            ),
            (
                "agent-builder", "web", "FREE WEB APP · NO CODE", "Agent Builder",
                "Hatch and evolve your own friendly AI", "companion for ChatGPT in ~10 minutes.",
                "Cloudflare Workers", "Try Live ↗", preview_agent_builder(theme), False, "",
            ),
            (
                "auto-ai-gen", "ai", "MULTI-MODEL CONTROL PLANE", "Auto AI Gen",
                "Autonomous AI engineering loop that", "plans, writes, cross-reviews & ships PRs.",
                "Python · Multi-Model", "View Repo ↗", preview_auto_ai_gen(theme), False, blink_css,
            ),
            (
                "hive-design", "hive", "APPLE DESIGN SYSTEM", "HiveDesign",
                "The shared colors, typography, and", "menus powering all Hive Apple apps.",
                "SwiftUI · iOS & Mac", "Explore ↗", preview_hive_design(theme), False, "",
            ),
            (
                "hive-kit", "hive", "SHARED APP ENGINE", "HiveKit",
                "The behind-the-scenes sync and", "sign-in engine shared by Hive apps.",
                "Swift Package", "Explore ↗", preview_hive_kit(theme), False, "",
            ),
        ]
        for slug, dom, eye, title, l1, l2, pill, cta, prev, use_fade, css in cards:
            write_svg(
                f"cards/{slug}-{theme}.svg",
                build_card_shell(f"card_{slug}_{theme}", theme, dom, eye, title, l1, l2, pill, cta, prev, use_fade, css),
            )

        # Mini Cards (balanced 2x3 grid: HiveDesign, HiveKit, LocalTripo3D, Plane Boarding Sim, Local Trainer, Weekly Cleanup)
        amber, _ = t["accents"]["hive"]
        emerald, _ = t["accents"]["world"]
        sky, _ = t["accents"]["ai"]
        violet, _ = t["accents"]["web"]
        minis = [
            (
                "hive-design", "hive", "SWIFTUI DESIGN SYSTEM", "HiveDesign",
                "Shared Look A typography, tokens & SwiftUI tiles",
                f'<text x="0" y="6" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="800" fill="{amber}">Aa</text>',
            ),
            (
                "hive-kit", "hive", "SHARED SWIFT ENGINE", "HiveKit",
                "Keychain, iCloud sync, Hive Drop & CLI shared core",
                f'<polygon points="0,-13 12,-6 12,6 0,13 -12,6 -12,-6" stroke="{amber}" stroke-width="2" fill="none"/><circle cx="0" cy="0" r="3" fill="{amber}"/>',
            ),
            (
                "local-tripo-3d", "world", "3D PIPELINE · BLENDER & MCP", "LocalTripo3D",
                "Zero-disk .GLB studio, Blender 5.3 add-on & MCP",
                f'<polygon points="0,-14 13,-7 13,7 0,14 -13,7 -13,-7" stroke="{emerald}" stroke-width="1.9" fill="none"/><path d="M0 -14 L0 0 M0 0 L13 -7 M0 0 L-13 -7 M0 0 L0 14" stroke="{emerald}" stroke-width="1.6" stroke-linecap="round"/>',
            ),
            (
                "plane-boarding-sim", "web", "INTERACTIVE SIM · CANVAS", "Plane Boarding Sim",
                "144-passenger Steffen vs. Random boarding sim",
                f'<path d="M0 -14 L3 -4 L13 2 L13 5 L3 2 L3 9 L7 12 L7 14 L0 12 L-7 14 L-7 12 L-3 9 L-3 2 L-13 5 L-13 2 L-3 -4 Z" stroke="{violet}" stroke-width="1.7" stroke-linejoin="round" fill="none"/>',
            ),
            (
                "local-trainer", "ai", "APPLE MLX · $0 CLOUD", "Local Trainer",
                "Fine-tune open-weight AI models on your Mac for $0",
                f'<rect x="-12" y="-12" width="24" height="24" rx="5" stroke="{sky}" stroke-width="2"/><text x="0" y="4" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="800" fill="{sky}">$0</text>',
            ),
            (
                "weekly-cleanup", "ai", "1-MIN MAC CHECK-UP", "Weekly Cleanup",
                "Audits backups, leaked secrets, and disk space",
                f'<path d="M0 -14 L12 -8 L12 2 C12 9 6 14 0 16 C-6 14 -12 9 -12 2 L-12 -8 Z" stroke="{sky}" stroke-width="2" fill="none"/><path d="M-5 1 L-1 5 L6 -3" stroke="{sky}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
            ),
            (
                "auto-ai-gen", "ai", "AI CODING ASSISTANT", "Auto AI Gen",
                "Writes, double-checks, and ships code safely",
                f'<path d="M-12 -6 L-2 -6 M-12 6 L12 6 M6 0 L12 6 L6 12" stroke="{sky}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="8" cy="-6" r="4" fill="{sky}"/>',
            ),
            (
                "agent-builder", "web", "FREE WEB APP · WORKERS", "Agent Builder",
                "Hatch a friendly AI helper in about 10 minutes",
                f'<ellipse cx="0" cy="0" rx="11" ry="14" stroke="{violet}" stroke-width="2"/><circle cx="-4" cy="2" r="1.8" fill="{violet}"/><circle cx="4" cy="2" r="1.8" fill="{violet}"/>',
            ),
        ]
        for slug, dom, eye, title, desc, ico in minis:
            write_svg(f"mini/{slug}-{theme}.svg", build_mini_card(slug, theme, dom, eye, title, desc, ico))

        # All 14 Repo Hero Banners
        banners = [
            ("world-simulator", "world", "INTERACTIVE 3D WORLD · PLAY LIVE", "World Simulator", "Zoom from a 63 µm human cell to a Brooklyn block, Earth, and the solar system", "Play in Browser · Rust / WASM · 3D"),
            ("eugeneicks", "arcade", "ARCADE GAME · IPHONE, IPAD & WEB", "EUGENEICKS", "Comedic urgent-care wave-survival arcade game built with Phaser & SwiftUI", "Play Live · iOS & Web"),
            ("hivemind-app", "hive", "IPHONE WEB APP · FREE", "HiveMind", "Use Apple Intelligence, Claude, and ChatGPT together from one iPhone screen", "iPhone Safari · Apple Shortcuts"),
            ("hivetempo-site", "hive", "IPHONE STUDIO · LIVE SITE", "HiveTempo Studio", "One iPhone studio to publish and grow every social channel you run", "YouTube · Instagram · TikTok · Pinterest"),
            ("agent-builder", "web", "FREE WEB APP · NO CODE", "Agent Builder", "Hatch and evolve your own friendly AI companion in about 10 minutes", "Works with ChatGPT Projects"),
            ("hive-design", "hive", "DESIGN SYSTEM · APPLE APPS", "HiveDesign", "The shared visual look, colors, and typography behind every Hive Apple app", "iPhone · Mac · Light & Dark"),
            ("hive-kit", "hive", "SHARED ENGINE · APPLE APPS", "HiveKit", "The shared behind-the-scenes engine keeping all Hive apps in sync", "Sync · Sign-In · Storage"),
            ("auto-ai-gen", "ai", "AI CODING ASSISTANT", "Auto AI Gen", "An AI coding assistant that writes, double-checks, and ships code safely", "Python · Multi-Model Review"),
            ("local-trainer", "ai", "FREE MAC AI TRAINING", "Local Trainer", "Train smarter AI models right on your Mac — for free, with no cloud fees", "Private · Apple Silicon · MLX · $0"),
            ("weekly-cleanup", "ai", "MAC HEALTH CHECK-UP", "Weekly Cleanup", "A 1-minute weekly check-up that keeps your Mac backed up and clutter-free", "Backups · Security · Disk Space"),
            ("duecheck-privacy", "neutral", "PRIVACY POLICY · DUECHECK", "DueCheck Privacy", "Confirms zero server storage — all vehicle data stays on your iPhone", "On-Device Privacy"),
            ("cozy-weighted-guide", "neutral", "GIFT GUIDE · HEAVY HUGS", "Heavy Hugs Guide", "Editorial gift guide for weighted plush toys", "Static Web Guide"),
            ("hivemind-studio", "hive", "PERSONAL PUBLISHING HOME", "HiveMind Studio", "Home page and privacy info for Noah's personal publishing tool", "Personal Tool"),
            ("hivemind-studio-legal", "neutral", "LEGAL & PRIVACY", "HiveMind Legal", "Terms of service and privacy policies for HiveMind apps", "Privacy & Terms"),
        ]
        for slug, dom, eye, title, sub, pill in banners:
            write_svg(
                f"banners/{slug}-{theme}.svg",
                build_repo_banner(slug, theme, dom, eye, title, sub, pill, banner_motif(slug, theme, dom)),
            )

        # All 9 Workflow Diagrams
        diagrams = [
            (
                "world-simulator", "world", "HOW IT WORKS · CONTINUOUS SCALE",
                [
                    ("STEP 01 · CELL TO STREET", "63 µm to Brooklyn", "Dive inside a human cell or walk a city block"),
                    ("STEP 02 · SIMULATE", "Living Earth", "Authoritative Rust simulation compiled to WASM"),
                    ("STEP 03 · POWERS", "Outbreak, Disaster, Aid", "Trigger storms, vaccines, or cell-level antibodies"),
                    ("STEP 04 · ORBIT", "11 AU Solar System", "Zoom seamlessly out to Mars, Jupiter, and asteroids"),
                ],
            ),
            (
                "hivemind-app", "hive", "HOW IT WORKS · ONE IPHONE SCREEN",
                [
                    ("STEP 01 · OPEN", "Add to Home Screen", "Install directly from iPhone Safari"),
                    ("STEP 02 · HAND OFF", "Apple Shortcut", "Routes your prompt straight to your AI apps"),
                    ("STEP 03 · ANSWER", "Your Own Logins", "Uses Apple, Claude, or ChatGPT on-device"),
                    ("STEP 04 · COMPARE", "Pick the Best", "Compare answers side-by-side privately"),
                ],
            ),
            (
                "hivetempo-site", "hive", "HOW IT WORKS · ONE IPHONE STUDIO",
                [
                    ("STEP 01 · CONNECT", "Official OAuth", "Link YouTube, Instagram, TikTok & Pinterest"),
                    ("STEP 02 · PLAN", "Unified Calendar", "Queue drafts and schedules from one screen"),
                    ("STEP 03 · COACH", "AI Performance Loop", "Sharpen hooks and pacing from real metrics"),
                    ("STEP 04 · PUBLISH", "Ship Everywhere", "Publish cleanly across every active channel"),
                ],
            ),
            (
                "agent-builder", "web", "HOW IT WORKS · ~10-MINUTE SETUP",
                [
                    ("STEP 01 · PICK EGG", "Choose a Creature", "Start right in your browser, no sign-up"),
                    ("STEP 02 · PERSONALIZE", "Pick Its Style", "Choose how it talks and helps you"),
                    ("STEP 03 · BUILD", "Generate Guide", "Turns your choices into clear instructions"),
                    ("STEP 04 · PASTE", "Use in ChatGPT", "Paste once into ChatGPT Projects"),
                ],
            ),
            (
                "hive-design", "hive", "HOW IT WORKS · SHARED APPLE LOOK",
                [
                    ("STEP 01 · COLORS", "Light & Dark Mode", "One palette shared across every app"),
                    ("STEP 02 · TEXT", "Look A Typography", "Avenir Next and clear hierarchy everywhere"),
                    ("STEP 03 · MENUS", "Buttons & Tiles", "Ready-made iPhone and Mac building blocks"),
                    ("STEP 04 · SYNCED", "Zero Drift", "Every Hive app feels like one family"),
                ],
            ),
            (
                "hive-kit", "hive", "HOW IT WORKS · SHARED APP ENGINE",
                [
                    ("STEP 01 · SIGN IN", "One Keychain Login", "Sign in once across every Hive app"),
                    ("STEP 02 · SYNC", "Live Updates", "Keeps your projects and tasks up to date"),
                    ("STEP 03 · SAVE", "Safe Storage", "Saves your data reliably on-device"),
                    ("STEP 04 · CONNECT", "Shared Core", "Lets Hive apps link together seamlessly"),
                ],
            ),
            (
                "auto-ai-gen", "ai", "HOW IT WORKS · SAFE AI CODING",
                [
                    ("STEP 01 · PLAN", "Pick the Next Task", "Organizes work into small, safe steps"),
                    ("STEP 02 · WRITE", "Edit the Code", "Makes clean, reversible file changes"),
                    ("STEP 03 · CHECK", "Second-AI Review", "Another AI model double-checks the work"),
                    ("STEP 04 · SHIP", "Open Pull Request", "Publishes only after every test passes"),
                ],
            ),
            (
                "local-trainer", "ai", "HOW IT WORKS · FREE MAC AI TRAINING",
                [
                    ("STEP 01 · PREPARE", "Load Examples", "Formats question-and-answer training data"),
                    ("STEP 02 · PROTECT", "Check Mac Memory", "Makes sure your Mac won't slow down"),
                    ("STEP 03 · TRAIN", "Run on Apple Chip", "Trains locally with MLX at $0 API cost"),
                    ("STEP 04 · VERIFY", "Prove It Improved", "Keeps the model only if it scores higher"),
                ],
            ),
            (
                "weekly-cleanup", "ai", "HOW IT WORKS · 1-MINUTE CHECK-UP",
                [
                    ("STEP 01 · BACKUPS", "Check Safety Nets", "Confirms your work is backed up to GitHub"),
                    ("STEP 02 · SECRETS", "Scan for Leaks", "Catches accidental API keys or passwords"),
                    ("STEP 03 · STORAGE", "Find Clutter", "Spots huge caches and leftover files"),
                    ("STEP 04 · REPORT", "Plain Summary", "Gives you a clear, readable checklist"),
                ],
            ),
        ]
        for slug, dom, header, steps in diagrams:
            write_svg(f"diagrams/{slug}-{theme}.svg", build_workflow_diagram(slug, theme, dom, header, steps))

    print("All v2 dark + light SVG assets regenerated successfully.")


if __name__ == "__main__":
    main()
