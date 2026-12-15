#!/usr/bin/env python3
"""
World-class SVG visual generator for ndabney562 GitHub profile and public repos.
Generates dark & light mode assets with real embedded screenshots, studio glass
aesthetics, true architectural connectors, and uniform responsive grids.
"""

from __future__ import annotations

import base64
import html
import os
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
        "surface_op": "0.86",
        "border": "#FFFFFF",
        "border_op": "0.11",
        "specular_op": "0.24",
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
        "specular_op": "0.80",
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
# 1. PROFILE HERO BANNER (960 x 300)
# ---------------------------------------------------------------------------
def build_profile_hero(theme: str) -> str:
    t = THEMES[theme]
    amber, amber2 = t["accents"]["hive"]
    emerald, emerald2 = t["accents"]["world"]
    sky, sky2 = t["accents"]["ai"]
    violet, _ = t["accents"]["web"]
    uid = f"hero_{theme}"
    w, h = 960, 300
    tile_bg = "#0C1426" if theme == "dark" else "#FFFFFF"
    tile_bd = "#FFFFFF" if theme == "dark" else "#0F172A"
    tile_bd_op = "0.12" if theme == "dark" else "0.10"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
{base_defs(uid, w, h, 20, theme, amber, sky, 740, 150)}
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#dots_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow2_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topedge_{uid})"/>

    <!-- Left Editorial Column -->
    <g>
      <rect x="48" y="40" width="246" height="26" rx="13" fill="{emerald}" fill-opacity="{t['pill_bg_op']}" stroke="{emerald}" stroke-opacity="{t['pill_bd_op']}"/>
      <circle cx="64" cy="53" r="4" fill="{emerald}"/>
      <text x="76" y="57" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.4" fill="{emerald}">NOAH DABNEY · BROOKLYN, NY</text>

      <text x="48" y="122" font-family="{SANS}" font-size="52" font-weight="800" letter-spacing="-1.6" fill="{t['ink']}">Noah Dabney</text>

      <text x="48" y="158" font-family="{SANS}" font-size="18" font-weight="400" fill="{t['sub']}">
        <tspan x="48" dy="0">Building everyday iPhone &amp; Mac apps, interactive</tspan>
        <tspan x="48" dy="26">3D worlds, and private, zero-cost AI tools.</tspan>
      </text>

      <!-- Three refined capability pills -->
      <g transform="translate(48, 224)">
        <rect x="0" y="0" width="122" height="30" rx="9" fill="{amber}" fill-opacity="{t['pill_bg_op']}" stroke="{amber}" stroke-opacity="{t['pill_bd_op']}"/>
        <circle cx="16" cy="15" r="3.5" fill="{amber}"/>
        <text x="27" y="19" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{amber}">iPhone &amp; Mac</text>

        <rect x="132" y="0" width="106" height="30" rx="9" fill="{emerald}" fill-opacity="{t['pill_bg_op']}" stroke="{emerald}" stroke-opacity="{t['pill_bd_op']}"/>
        <circle cx="148" cy="15" r="3.5" fill="{emerald}"/>
        <text x="159" y="19" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{emerald}">3D Worlds</text>

        <rect x="248" y="0" width="114" height="30" rx="9" fill="{sky}" fill-opacity="{t['pill_bg_op']}" stroke="{sky}" stroke-opacity="{t['pill_bd_op']}"/>
        <circle cx="264" cy="15" r="3.5" fill="{sky}"/>
        <text x="275" y="19" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{sky}">Private AI</text>
      </g>
    </g>

    <!-- Right Studio Bento Glass Cluster -->
    <g transform="translate(572, 34)">
      <!-- Outer soft container -->
      <rect x="0" y="0" width="340" height="232" rx="18" fill="{tile_bg}" fill-opacity="0.72" stroke="{tile_bd}" stroke-opacity="{tile_bd_op}"/>

      <!-- Tile 1: Apple Apps (top-left) -->
      <g transform="translate(14, 14)">
        <rect x="0" y="0" width="150" height="106" rx="12" fill="{t['surface2']}" fill-opacity="{t['surface_op']}" stroke="{amber}" stroke-opacity="0.34"/>
        <text x="14" y="23" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{amber}">HIVE APPS</text>
        <!-- Mini iPhone device silhouette -->
        <rect x="16" y="34" width="44" height="58" rx="9" fill="{t['bg0']}" stroke="{amber}" stroke-width="1.4"/>
        <rect x="31" y="39" width="14" height="3" rx="1.5" fill="{t['muted']}" fill-opacity="0.5"/>
        <rect x="22" y="48" width="32" height="14" rx="3.5" fill="{amber}" fill-opacity="0.22" stroke="{amber}" stroke-opacity="0.6" stroke-width="0.9"/>
        <rect x="22" y="66" width="14" height="16" rx="3.5" fill="{violet}" fill-opacity="0.28"/>
        <rect x="40" y="66" width="14" height="16" rx="3.5" fill="{sky}" fill-opacity="0.25"/>
        <!-- Mini metrics -->
        <text x="72" y="54" font-family="{SANS}" font-size="13" font-weight="700" fill="{t['ink']}">SwiftUI</text>
        <text x="72" y="70" font-family="{SANS}" font-size="10.5" fill="{t['muted']}">Design +</text>
        <text x="72" y="84" font-family="{SANS}" font-size="10.5" fill="{t['muted']}">Sync Kit</text>
      </g>

      <!-- Tile 2: 3D Earth (top-right) -->
      <g transform="translate(176, 14)">
        <rect x="0" y="0" width="150" height="106" rx="12" fill="{t['surface2']}" fill-opacity="{t['surface_op']}" stroke="{emerald}" stroke-opacity="0.34"/>
        <text x="14" y="23" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{emerald}">3D EARTH</text>
        <!-- Orbital globe -->
        <g transform="translate(75, 65)">
          <circle cx="0" cy="0" r="26" fill="{emerald}" fill-opacity="0.10" stroke="{emerald}" stroke-width="1.6"/>
          <ellipse cx="0" cy="0" rx="26" ry="9" fill="none" stroke="{emerald}" stroke-opacity="0.55" stroke-width="1.1"/>
          <ellipse cx="0" cy="0" rx="12" ry="26" fill="none" stroke="{emerald}" stroke-opacity="0.40" stroke-width="1.1"/>
          <ellipse cx="0" cy="0" rx="36" ry="12" fill="none" stroke="{emerald2}" stroke-width="1.3" stroke-dasharray="3 3" transform="rotate(-20)"/>
          <circle cx="29" cy="-12" r="3.5" fill="{emerald2}"/>
          <circle cx="-6" cy="-7" r="2.8" fill="{amber}"/>
        </g>
      </g>

      <!-- Tile 3: Private AI Backbone (bottom-wide) -->
      <g transform="translate(14, 132)">
        <rect x="0" y="0" width="312" height="86" rx="12" fill="{t['surface2']}" fill-opacity="{t['surface_op']}" stroke="{sky}" stroke-opacity="0.34"/>
        <text x="14" y="23" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.2" fill="{sky}">PRIVATE AI · $0 CLOUD LOOP</text>
        <!-- Node graph: 3 sources -> Hub -->
        <path d="M 82 44 C 122 44, 132 54, 166 54" stroke="{amber}" stroke-width="1.5" stroke-opacity="0.75" fill="none"/>
        <path d="M 82 66 C 122 66, 132 54, 166 54" stroke="{sky}" stroke-width="1.5" stroke-opacity="0.75" fill="none"/>
        <path d="M 218 54 L 244 54" stroke="{emerald}" stroke-width="1.6" fill="none"/>

        <rect x="14" y="34" width="68" height="20" rx="6" fill="{amber}" fill-opacity="0.15" stroke="{amber}" stroke-opacity="0.5"/>
        <text x="48" y="48" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{amber}">APPLE</text>

        <rect x="14" y="57" width="68" height="20" rx="6" fill="{sky}" fill-opacity="0.15" stroke="{sky}" stroke-opacity="0.5"/>
        <text x="48" y="71" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="600" fill="{sky}">MODELS</text>

        <rect x="166" y="40" width="52" height="28" rx="8" fill="{t['bg0']}" stroke="{sky}" stroke-width="1.4"/>
        <text x="192" y="58" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{t['ink']}">HIVE</text>

        <rect x="244" y="40" width="54" height="28" rx="8" fill="{emerald}" fill-opacity="0.16" stroke="{emerald}" stroke-opacity="0.55"/>
        <text x="271" y="58" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{emerald}">LOCAL</text>
      </g>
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
) -> str:
    t = THEMES[theme]
    acc, acc2 = t["accents"][domain]
    w, h = 440, 430
    fade_c = t["fade_color"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
{base_defs(uid, w, h, 18, theme, acc, acc2, 360, 320)}
  <defs>
    <linearGradient id="fade_{uid}" x1="0" y1="186" x2="0" y2="246" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{fade_c}" stop-opacity="0"/>
      <stop offset="100%" stop-color="{fade_c}" stop-opacity="1"/>
    </linearGradient>
    <clipPath id="vp_{uid}">
      <rect x="12" y="12" width="416" height="226" rx="12"/>
    </clipPath>
  </defs>
  <g clip-path="url(#clip_{uid})">
    <rect width="{w}" height="{h}" fill="url(#bg_{uid})"/>
    <rect width="{w}" height="{h}" fill="url(#glow_{uid})"/>
    <rect x="0" y="0" width="{w}" height="2.5" fill="url(#topedge_{uid})"/>

    <!-- Top Showcase Viewport (inset glass frame) -->
    <g clip-path="url(#vp_{uid})">
      {preview_svg}
      <rect x="12" y="186" width="416" height="52" fill="url(#fade_{uid})"/>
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
      <rect x="24" y="376" width="{max(118, len(pill)*8 + 26)}" height="30" rx="8" fill="{acc}" fill-opacity="{t['pill_bg_op']}" stroke="{acc}" stroke-opacity="{t['pill_bd_op']}"/>
      <text x="37" y="395" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{acc}">{esc(pill)}</text>

      <rect x="306" y="376" width="110" height="30" rx="8" fill="{t['btn_bg']}" fill-opacity="{t['btn_bg_op']}" stroke="{t['btn_bd']}" stroke-opacity="{t['btn_bd_op']}"/>
      <text x="361" y="395" text-anchor="middle" font-family="{SANS}" font-size="13" font-weight="700" fill="{t['ink']}">{esc(cta)}</text>
    </g>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


def preview_world_simulator() -> str:
    s1 = b64_img("world-sim-street.jpg")
    s2 = b64_img("world-sim-planet.jpg")
    s3 = b64_img("world-sim-solar.jpg")
    return f"""
      <image x="12" y="12" width="416" height="142" preserveAspectRatio="xMidYMid slice" href="{s1}"/>
      <image x="12" y="156" width="207" height="82" preserveAspectRatio="xMidYMid slice" href="{s2}"/>
      <image x="221" y="156" width="207" height="82" preserveAspectRatio="xMidYMid slice" href="{s3}"/>
      <line x1="12" y1="155" x2="428" y2="155" stroke="#090D16" stroke-width="2"/>
      <line x1="220" y1="156" x2="220" y2="238" stroke="#090D16" stroke-width="2"/>
      <rect x="22" y="22" width="66" height="20" rx="6" fill="#090D16" fill-opacity="0.78" stroke="#10B981" stroke-opacity="0.55"/>
      <text x="55" y="35" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.0" fill="#34D399">STREET</text>
      <rect x="22" y="164" width="66" height="19" rx="6" fill="#090D16" fill-opacity="0.78" stroke="#FFFFFF" stroke-opacity="0.22"/>
      <text x="55" y="177" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.9" fill="#F8FAFC">PLANET</text>
      <rect x="230" y="164" width="102" height="19" rx="6" fill="#090D16" fill-opacity="0.78" stroke="#FFFFFF" stroke-opacity="0.22"/>
      <text x="281" y="177" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.9" fill="#F8FAFC">SOLAR SYSTEM</text>"""


def preview_hivemind_app() -> str:
    img = b64_img("hivemind-iphone.jpg")
    return f"""
      <rect x="12" y="12" width="416" height="226" fill="#0B1120"/>
      <image x="12" y="12" width="416" height="226" preserveAspectRatio="xMidYMin slice" href="{img}"/>
      <rect x="314" y="22" width="104" height="20" rx="6" fill="#090D16" fill-opacity="0.82" stroke="#F59E0B" stroke-opacity="0.55"/>
      <text x="366" y="35" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="0.9" fill="#FBBF24">REAL ANSWER</text>"""


def preview_hivetempo_site() -> str:
    img = b64_img("hivetempo-hero.jpg")
    return f"""
      <image x="12" y="12" width="416" height="226" preserveAspectRatio="xMidYMin slice" href="{img}"/>
      <rect x="22" y="22" width="84" height="20" rx="6" fill="#090D16" fill-opacity="0.80" stroke="#F59E0B" stroke-opacity="0.55"/>
      <circle cx="34" cy="32" r="3" fill="#10B981"/>
      <text x="43" y="35" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="0.9" fill="#F8FAFC">LIVE SITE</text>"""


def preview_agent_builder() -> str:
    img = b64_img("agent-builder-hero.jpg")
    return f"""
      <image x="12" y="12" width="416" height="226" preserveAspectRatio="xMidYMin slice" href="{img}"/>
      <rect x="22" y="22" width="90" height="20" rx="6" fill="#090D16" fill-opacity="0.80" stroke="#A78BFA" stroke-opacity="0.60"/>
      <circle cx="34" cy="32" r="3" fill="#A78BFA"/>
      <text x="43" y="35" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="0.9" fill="#F8FAFC">WEB APP</text>"""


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
      <!-- Typography specimen tile -->
      <rect x="26" y="26" width="184" height="114" rx="12" fill="{card}" stroke="{bd}" stroke-opacity="0.12"/>
      <text x="42" y="48" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{amber}">TYPOGRAPHY · LOOK A</text>
      <text x="42" y="96" font-family="{SANS}" font-size="42" font-weight="800" letter-spacing="-1.2" fill="{t['ink']}">Aa</text>
      <text x="108" y="76" font-family="{SANS}" font-size="13" font-weight="700" fill="{t['ink']}">Avenir Next</text>
      <text x="108" y="94" font-family="{SANS}" font-size="11" fill="{t['muted']}">Dynamic Type</text>
      <text x="42" y="124" font-family="{MONO}" font-size="10" fill="{t['muted']}">iOS · macOS · Dark &amp; Light</text>

      <!-- Color token swatches -->
      <rect x="222" y="26" width="192" height="114" rx="12" fill="{card}" stroke="{bd}" stroke-opacity="0.12"/>
      <text x="236" y="48" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="{t['muted']}">SEMANTIC TOKENS</text>
      <rect x="236" y="60" width="36" height="36" rx="8" fill="{amber}"/>
      <rect x="280" y="60" width="36" height="36" rx="8" fill="{violet}"/>
      <rect x="324" y="60" width="36" height="36" rx="8" fill="{emerald}"/>
      <rect x="368" y="60" width="36" height="36" rx="8" fill="{sky}"/>
      <text x="254" y="114" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t['muted']}">HIVE</text>
      <text x="298" y="114" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t['muted']}">TILE</text>
      <text x="342" y="114" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t['muted']}">OK</text>
      <text x="386" y="114" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t['muted']}">SYNC</text>

      <!-- Bottom component bar -->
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
    bd = "#FFFFFF" if theme == "dark" else "#0F172A"
    return f"""
      <rect x="12" y="12" width="416" height="226" fill="{canvas}"/>
      <!-- Radiating sync paths -->
      <path d="M 118 74 C 154 74, 158 118, 178 118" stroke="{amber}" stroke-width="1.8" stroke-opacity="0.75" fill="none"/>
      <path d="M 118 164 C 154 164, 158 118, 178 118" stroke="{sky}" stroke-width="1.8" stroke-opacity="0.75" fill="none"/>
      <path d="M 262 118 C 282 118, 286 74, 322 74" stroke="{emerald}" stroke-width="1.8" stroke-opacity="0.75" fill="none"/>
      <path d="M 262 118 C 282 118, 286 164, 322 164" stroke="{amber}" stroke-width="1.8" stroke-opacity="0.75" fill="none"/>

      <!-- Left nodes -->
      <rect x="30" y="50" width="88" height="48" rx="11" fill="{card}" stroke="{amber}" stroke-opacity="0.5"/>
      <text x="74" y="71" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{t['ink']}">Keychain</text>
      <text x="74" y="87" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{amber}">SINGLE SIGN-IN</text>

      <rect x="30" y="140" width="88" height="48" rx="11" fill="{card}" stroke="{sky}" stroke-opacity="0.5"/>
      <text x="74" y="161" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{t['ink']}">iCloud</text>
      <text x="74" y="177" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{sky}">LIVE SYNC</text>

      <!-- Center Hub -->
      <rect x="178" y="86" width="84" height="64" rx="14" fill="{amber}" fill-opacity="0.16" stroke="{amber}" stroke-width="1.8"/>
      <text x="220" y="114" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="800" fill="{t['ink']}">HiveKit</text>
      <text x="220" y="133" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{amber}">SWIFT PKG</text>

      <!-- Right nodes -->
      <rect x="322" y="50" width="88" height="48" rx="11" fill="{card}" stroke="{emerald}" stroke-opacity="0.5"/>
      <text x="366" y="71" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{t['ink']}">iPhone</text>
      <text x="366" y="87" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{emerald}">HIVE APPS</text>

      <rect x="322" y="140" width="88" height="48" rx="11" fill="{card}" stroke="{amber}" stroke-opacity="0.5"/>
      <text x="366" y="161" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="700" fill="{t['ink']}">Mac</text>
      <text x="366" y="177" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{amber}">SHARED CORE</text>"""


def preview_auto_ai_gen(theme: str) -> str:
    t = THEMES[theme]
    sky, _ = t["accents"]["ai"]
    emerald, _ = t["accents"]["world"]
    canvas = "#0B1222" if theme == "dark" else "#F1F5F9"
    card = "#111B33" if theme == "dark" else "#FFFFFF"
    steps = [("PLAN", sky), ("WRITE", sky), ("REVIEW", emerald), ("SHIP", emerald)]
    items = []
    for i, (lbl, col) in enumerate(steps):
        x = 34 + i * 96
        items.append(f'<rect x="{x}" y="96" width="76" height="44" rx="10" fill="{card}" stroke="{col}" stroke-opacity="0.6"/>')
        items.append(f'<text x="{x+38}" y="122" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{col}">{lbl}</text>')
        if i < 3:
            items.append(f'<line x1="{x+76}" y1="118" x2="{x+96}" y2="118" stroke="{col}" stroke-width="1.6"/>')
    return f'<rect x="12" y="12" width="416" height="226" fill="{canvas}"/>' + "".join(items)


# ---------------------------------------------------------------------------
# 3. ARCHITECTURE DIAGRAM — WITH REAL CONNECTION PATHS (920 x 390)
# ---------------------------------------------------------------------------
def build_architecture(theme: str) -> str:
    t = THEMES[theme]
    amber, _ = t["accents"]["hive"]
    emerald, _ = t["accents"]["world"]
    sky, _ = t["accents"]["ai"]
    violet, _ = t["accents"]["web"]
    uid = f"arch_{theme}"
    w, h = 920, 390
    zone_bg = "#0C1426" if theme == "dark" else "#FFFFFF"
    node_bg = "#0F1A30" if theme == "dark" else "#F8FAFC"

    def node(x: int, y: int, nw: int, nh: int, col: str, title: str, sub: str, badge: str = "") -> str:
        b_svg = ""
        if badge:
            bw = len(badge) * 6.4 + 14
            b_svg = (
                f'<rect x="{x+nw-bw-12:.0f}" y="{y+12}" width="{bw:.0f}" height="18" rx="5" '
                f'fill="{col}" fill-opacity="{t["pill_bg_op"]}" stroke="{col}" stroke-opacity="{t["pill_bd_op"]}"/>'
                f'<text x="{x+nw-bw/2-12:.0f}" y="{y+24}" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" fill="{col}">{esc(badge)}</text>'
            )
        return f"""
    <g>
      <rect x="{x}" y="{y}" width="{nw}" height="{nh}" rx="12" fill="{node_bg}" stroke="{col}" stroke-opacity="0.45" stroke-width="1.3"/>
      <rect x="{x}" y="{y+10}" width="3.5" height="{nh-20}" rx="1.75" fill="{col}"/>
      <text x="{x+16}" y="{y+28}" font-family="{SANS}" font-size="15" font-weight="800" fill="{t['ink']}">{esc(title)}</text>
      <text x="{x+16}" y="{y+48}" font-family="{SANS}" font-size="12" fill="{t['muted']}">{esc(sub)}</text>
      {b_svg}
    </g>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">
{base_defs(uid, w, h, 20, theme, amber, sky, 460, 195)}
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
    <rect x="24" y="24" width="424" height="342" rx="16" fill="{zone_bg}" fill-opacity="0.72" stroke="{amber}" stroke-opacity="0.32"/>
    <circle cx="44" cy="48" r="3.5" fill="{amber}"/>
    <text x="55" y="52" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.5" fill="{amber}">HIVE APPLE ECOSYSTEM</text>

    {node(42, 68, 388, 66, amber, "HiveTempo Studio", "iPhone social publishing & AI performance coach", "LIVE SITE")}
    {node(42, 146, 388, 66, amber, "HiveMind", "iPhone web app + Shortcut for Apple, Claude & ChatGPT", "FREE WEB")}

    <!-- Upward foundation connectors: HiveDesign & HiveKit -> Hive Apps -->
    <path d="M 134 272 L 134 218" stroke="{amber}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arr_amber_{theme})"/>
    <path d="M 336 272 L 336 218" stroke="{amber}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arr_amber_{theme})"/>
    <rect x="172" y="232" width="128" height="20" rx="10" fill="{t['bg0']}" stroke="{amber}" stroke-opacity="0.45"/>
    <text x="236" y="245" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.8" fill="{amber}">POWERS ALL APPS</text>

    {node(42, 274, 186, 72, amber, "HiveDesign", "Shared Look A UI & tokens")}
    {node(244, 274, 186, 72, amber, "HiveKit", "Shared Keychain & sync")}

    <!-- Zone 2: Interactive Worlds & Web (Top Right) -->
    <rect x="472" y="24" width="424" height="148" rx="16" fill="{zone_bg}" fill-opacity="0.72" stroke="{emerald}" stroke-opacity="0.32"/>
    <circle cx="492" cy="48" r="3.5" fill="{emerald}"/>
    <text x="503" y="52" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.5" fill="{emerald}">INTERACTIVE WORLDS &amp; WEB</text>

    {node(490, 68, 188, 84, emerald, "World Simulator", "Living 3D Earth in WASM", "3D")}
    {node(692, 68, 186, 84, violet, "Agent Builder", "Hatch an AI helper", "WEB")}

    <!-- Zone 3: Private Mac & AI Backbone (Bottom Right) -->
    <rect x="472" y="218" width="424" height="148" rx="16" fill="{zone_bg}" fill-opacity="0.72" stroke="{sky}" stroke-opacity="0.32"/>
    <circle cx="492" cy="242" r="3.5" fill="{sky}"/>
    <text x="503" y="246" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.5" fill="{sky}">PRIVATE MAC &amp; AI BACKBONE · $0 CLOUD</text>

    {node(490, 264, 122, 82, sky, "Auto AI Gen", "Code & review")}
    {node(623, 264, 122, 82, sky, "Local Trainer", "Mac AI models")}
    {node(756, 264, 122, 82, sky, "Weekly Check", "Backups & audit")}

    <!-- Cross-zone connectors: Mac Backbone -> Interactive Web & Hive Ecosystem -->
    <path d="M 684 218 L 684 178" stroke="{sky}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arr_sky_{theme})"/>
    <path d="M 472 292 C 458 292, 460 179, 452 179" stroke="{sky}" stroke-width="1.8" stroke-dasharray="4 3" marker-end="url(#arr_sky_{theme})"/>
    <rect x="598" y="185" width="172" height="20" rx="10" fill="{t['bg0']}" stroke="{sky}" stroke-opacity="0.45"/>
    <text x="684" y="198" text-anchor="middle" font-family="{MONO}" font-size="9" font-weight="700" letter-spacing="0.8" fill="{sky}">BUILDS, TESTS &amp; AUDITS</text>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 4. MINI TOOL CARDS (440 x 126)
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

    <!-- Left Glass Icon Badge -->
    <rect x="20" y="29" width="64" height="68" rx="14" fill="{acc}" fill-opacity="{t['pill_bg_op']}" stroke="{acc}" stroke-opacity="{t['pill_bd_op']}"/>
    <g transform="translate(52, 63)">{icon_svg}</g>

    <!-- Copy -->
    <text x="100" y="42" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.3" fill="{acc}">{esc(eyebrow)}</text>
    <text x="100" y="70" font-family="{SANS}" font-size="21" font-weight="800" letter-spacing="-0.4" fill="{t['ink']}">{esc(title)}</text>
    <text x="100" y="94" font-family="{SANS}" font-size="13.5" fill="{t['sub']}">{esc(desc)}</text>

    <!-- Arrow Pill -->
    <rect x="386" y="46" width="34" height="34" rx="10" fill="{t['btn_bg']}" fill-opacity="{t['btn_bg_op']}" stroke="{t['btn_bd']}" stroke-opacity="{t['btn_bd_op']}"/>
    <text x="403" y="68" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="700" fill="{t['ink']}">↗</text>
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 5. REPO HERO BANNERS (920 x 256)
# ---------------------------------------------------------------------------
def build_repo_banner(
    slug: str,
    theme: str,
    domain: str,
    eyebrow: str,
    title: str,
    subtitle: str,
    pill: str,
    motif_svg: str,
) -> str:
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

    <!-- Left Copy -->
    <circle cx="52" cy="48" r="4" fill="{acc}"/>
    <text x="65" y="52" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.6" fill="{acc}">{esc(eyebrow)}</text>

    <text x="48" y="112" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="-1.2" fill="{t['ink']}">{esc(title)}</text>

    <text x="48" y="148" font-family="{SANS}" font-size="17" fill="{t['sub']}">{esc(subtitle)}</text>

    <rect x="48" y="186" width="{pill_w:.0f}" height="32" rx="9" fill="{acc}" fill-opacity="{t['pill_bg_op']}" stroke="{acc}" stroke-opacity="{t['pill_bd_op']}"/>
    <text x="65" y="206" font-family="{MONO}" font-size="12" font-weight="600" fill="{acc}">{esc(pill)}</text>

    <!-- Right Domain Showcase Frame -->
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
def build_workflow_diagram(
    slug: str,
    theme: str,
    domain: str,
    header: str,
    steps: list[tuple[str, str, str]],
) -> str:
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

    <!-- Flow connectors: 01 -> 02, 02 -> 03, 03 -> 04 -->
    <line x1="444" y1="103" x2="470" y2="103" stroke="{acc}" stroke-width="1.8" marker-end="url(#wfarr_{uid})"/>
    <path d="M 684 146 L 684 156 L 236 156 L 236 162" stroke="{acc}" stroke-opacity="0.55" stroke-width="1.5" stroke-dasharray="4 3" fill="none" marker-end="url(#wfarr_{uid})"/>
    <line x1="444" y1="209" x2="470" y2="209" stroke="{acc}" stroke-width="1.8" marker-end="url(#wfarr_{uid})"/>

    {''.join(cards_svg)}
  </g>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
</svg>"""


# ---------------------------------------------------------------------------
# 7. SECTION DIVIDER (920 x 24)
# ---------------------------------------------------------------------------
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


# ---------------------------------------------------------------------------
# MOTIF HELPERS FOR BANNERS & MINI CARDS
# ---------------------------------------------------------------------------
def banner_motif(slug: str, theme: str, domain: str) -> str:
    t = THEMES[theme]
    acc, acc2 = t["accents"][domain]
    if slug == "world-simulator":
        return f"""
      <g transform="translate(112, 92)">
        <circle cx="0" cy="0" r="48" fill="{acc}" fill-opacity="0.10" stroke="{acc}" stroke-width="2"/>
        <ellipse cx="0" cy="0" rx="48" ry="17" fill="none" stroke="{acc}" stroke-opacity="0.55" stroke-width="1.2"/>
        <ellipse cx="0" cy="0" rx="22" ry="48" fill="none" stroke="{acc}" stroke-opacity="0.40" stroke-width="1.2"/>
        <ellipse cx="0" cy="0" rx="68" ry="22" fill="none" stroke="{acc2}" stroke-width="1.5" stroke-dasharray="4 4" transform="rotate(-22)"/>
        <circle cx="56" cy="-23" r="5" fill="{acc2}"/>
        <rect x="-24" y="-12" width="48" height="24" rx="7" fill="{t['bg0']}" stroke="{acc}" stroke-width="1.4"/>
        <text x="0" y="4" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="800" fill="{acc}">1:1</text>
      </g>
      <text x="112" y="168" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">STREET · PLANET · ORBIT</text>"""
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
      <text x="112" y="166" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.2" fill="{t['muted']}">APPLE SILICON · PRIVATE</text>"""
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
    # Default clean emblem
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
        # 1. Profile hero
        write_svg(f"profile-{theme}.svg", build_profile_hero(theme))

        # 2. Architecture map
        write_svg(f"architecture-{theme}.svg", build_architecture(theme))

        # 3. Divider
        write_svg(f"dividers/rule-{theme}.svg", build_divider(theme))

        # 4. Featured Cards (all uniform 440x430)
        cards = [
            (
                "world-simulator", "world", "LIVE 3D WORLD", "World Simulator",
                "Zoom smoothly from a Brooklyn", "street block out to the solar system.",
                "Play in Browser", "Play Live ↗", preview_world_simulator(),
            ),
            (
                "hivemind-app", "hive", "IPHONE WEB APP · FREE", "HiveMind",
                "Ask Apple Intelligence, Claude, and", "ChatGPT from one iPhone screen.",
                "Safari + Shortcut", "Try Live ↗", preview_hivemind_app(),
            ),
            (
                "hivetempo-site", "hive", "LIVE SITE · STUDIO", "HiveTempo Studio",
                "One iPhone studio to publish and", "grow every social channel you run.",
                "YouTube · IG · TikTok", "Visit Site ↗", preview_hivetempo_site(),
            ),
            (
                "agent-builder", "web", "FREE WEB APP", "Agent Builder",
                "Hatch and customize your own", "friendly AI helper in about 10 minutes.",
                "No Code Needed", "Try Live ↗", preview_agent_builder(),
            ),
            (
                "hive-design", "hive", "APPLE DESIGN SYSTEM", "HiveDesign",
                "The shared colors, typography, and", "menus powering all Hive Apple apps.",
                "iPhone & Mac", "Explore ↗", preview_hive_design(theme),
            ),
            (
                "hive-kit", "hive", "SHARED APP ENGINE", "HiveKit",
                "The behind-the-scenes sync and", "sign-in engine shared by Hive apps.",
                "iPhone & Mac", "Explore ↗", preview_hive_kit(theme),
            ),
            (
                "auto-ai-gen", "ai", "CONTROL PLANE · PYTHON", "Auto AI Gen",
                "Durable control plane for autonomous", "multi-model AI engineering workflows.",
                "Python · Multi-Model", "View Repo ↗", preview_auto_ai_gen(theme),
            ),
        ]
        for slug, dom, eye, title, l1, l2, pill, cta, prev in cards:
            write_svg(
                f"cards/{slug}-{theme}.svg",
                build_card_shell(f"card_{slug}_{theme}", theme, dom, eye, title, l1, l2, pill, cta, prev),
            )

        # 5. Mini Cards
        sky, _ = t["accents"]["ai"]
        violet, _ = t["accents"]["web"]
        minis = [
            (
                "auto-ai-gen", "ai", "AI CODING ASSISTANT", "Auto AI Gen",
                "Writes, double-checks, and ships code safely",
                f'<path d="M-12 -6 L-2 -6 M-12 6 L12 6 M6 0 L12 6 L6 12" stroke="{sky}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="8" cy="-6" r="4" fill="{sky}"/>',
            ),
            (
                "local-trainer", "ai", "FREE MAC AI TRAINING", "Local Trainer",
                "Train smarter AI on your Mac with $0 cloud fees",
                f'<rect x="-12" y="-12" width="24" height="24" rx="5" stroke="{sky}" stroke-width="2"/><text x="0" y="4" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="800" fill="{sky}">$0</text>',
            ),
            (
                "weekly-cleanup", "ai", "1-MIN MAC CHECK-UP", "Weekly Cleanup",
                "Audits backups, leaked secrets, and disk space",
                f'<path d="M0 -14 L12 -8 L12 2 C12 9 6 14 0 16 C-6 14 -12 9 -12 2 L-12 -8 Z" stroke="{sky}" stroke-width="2" fill="none"/><path d="M-5 1 L-1 5 L6 -3" stroke="{sky}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
            ),
            (
                "agent-builder", "web", "FREE WEB APP · WORKERS", "Agent Builder",
                "Hatch a friendly AI helper in about 10 minutes",
                f'<ellipse cx="0" cy="0" rx="11" ry="14" stroke="{violet}" stroke-width="2"/><circle cx="-4" cy="2" r="1.8" fill="{violet}"/><circle cx="4" cy="2" r="1.8" fill="{violet}"/>',
            ),
        ]
        for slug, dom, eye, title, desc, ico in minis:
            write_svg(f"mini/{slug}-{theme}.svg", build_mini_card(slug, theme, dom, eye, title, desc, ico))

        # 6. All 14 Repo Hero Banners (with corrected factual copy!)
        banners = [
            ("world-simulator", "world", "INTERACTIVE 3D WORLD · PLAY LIVE", "World Simulator", "Explore a living 3D Earth — zoom from a Brooklyn block to the solar system", "Play in Browser · Rust / WASM · 3D"),
            ("hivemind-app", "hive", "IPHONE WEB APP · FREE", "HiveMind", "Use Apple Intelligence, Claude, and ChatGPT together from one iPhone screen", "iPhone Safari · Apple Shortcuts"),
            ("hivetempo-site", "hive", "IPHONE STUDIO · LIVE SITE", "HiveTempo Studio", "One iPhone studio to publish and grow every social channel you run", "YouTube · Instagram · TikTok · Pinterest"),
            ("agent-builder", "web", "FREE WEB APP · NO CODE", "Agent Builder", "Hatch and customize your own friendly AI helper in about 10 minutes", "Works with ChatGPT Projects"),
            ("hive-design", "hive", "DESIGN SYSTEM · APPLE APPS", "HiveDesign", "The shared visual look, colors, and typography behind every Hive Apple app", "iPhone · Mac · Light & Dark"),
            ("hive-kit", "hive", "SHARED ENGINE · APPLE APPS", "HiveKit", "The shared behind-the-scenes engine keeping all Hive apps in sync", "Sync · Sign-In · Storage"),
            ("auto-ai-gen", "ai", "AI CODING ASSISTANT", "Auto AI Gen", "An AI coding assistant that writes, double-checks, and ships code safely", "Python · Automated Review"),
            ("local-trainer", "ai", "FREE MAC AI TRAINING", "Local Trainer", "Train smarter AI models right on your Mac — for free, with no cloud fees", "Private · Apple Silicon · $0"),
            ("weekly-cleanup", "ai", "MAC HEALTH CHECK-UP", "Weekly Cleanup", "A 1-minute weekly check-up that keeps your Mac backed up and clutter-free", "Backups · Security · Disk Space"),
            ("eugeneicks", "arcade", "ARCADE GAME · IPHONE & WEB", "EUGENEICKS", "Fast-paced urgent-care arcade game for iPhone, iPad, and the web", "Play Live · iOS & Web"),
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

        # 7. All 9 Workflow Diagrams (including brand-new hivetempo-site!)
        diagrams = [
            (
                "world-simulator", "world", "HOW IT WORKS · CONTINUOUS SCALE",
                [
                    ("STEP 01 · ZOOM", "Street to Space", "One smooth camera from Brooklyn to orbit"),
                    ("STEP 02 · SIMULATE", "Living Residents", "Daily routines, homes, and neighborhoods"),
                    ("STEP 03 · INSPECT", "Click Any Building", "See real occupancy and live activity"),
                    ("STEP 04 · PLAY", "Browser & WASM", "Authoritative Rust simulation in the browser"),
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
                    ("STEP 03 · TRAIN", "Run on Apple Chip", "Trains locally at $0 API cost"),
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

    print("All dark + light SVG assets regenerated successfully.")


if __name__ == "__main__":
    main()
