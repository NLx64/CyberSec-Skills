#!/usr/bin/env python3
"""Deterministic stdlib-only SVG asset generator for NLx64/CyberSec-Skills.

Implements the Hacktron.ai x NLx64 Architectural Drafting design system
(exact dark/light tokens, sharp rx=0 plates, registration marks, CAD callouts,
and prefers-reduced-motion accessibility).
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"


@dataclass(frozen=True)
class ThemePalette:
    name: str
    bg_canvas: str
    bg_plate: str
    rule_faint: str
    rule_subtle: str
    rule_strong: str
    ink_primary: str
    ink_secondary: str
    ink_muted: str
    ink_callout: str
    line_primary: str
    line_secondary: str
    line_contour: str
    signal_vermilion: str
    signal_vermilion_soft: str
    signal_sage: str
    signal_slate: str
    hatch_light: str
    hatch_dark: str


DARK_PALETTE = ThemePalette(
    name="dark",
    bg_canvas="#151412",
    bg_plate="#191815",
    rule_faint="#23211D",
    rule_subtle="#2E2B26",
    rule_strong="#46423A",
    ink_primary="#ECE6D6",
    ink_secondary="#B8B0A0",
    ink_muted="#7A7468",
    ink_callout="#6E695E",
    line_primary="#E6DFCE",
    line_secondary="#6A655B",
    line_contour="#34312B",
    signal_vermilion="#C94A38",
    signal_vermilion_soft="#8F3528",
    signal_sage="#6A907A",
    signal_slate="#5A7EA6",
    hatch_light="#CFC8B8",
    hatch_dark="#5A7D6A",
)

LIGHT_PALETTE = ThemePalette(
    name="light",
    bg_canvas="#F4F1E8",
    bg_plate="#ECE8DC",
    rule_faint="#E3DFD3",
    rule_subtle="#D5D0C2",
    rule_strong="#B0AA9B",
    ink_primary="#1A1916",
    ink_secondary="#4A463E",
    ink_muted="#736E63",
    ink_callout="#7D786C",
    line_primary="#22201C",
    line_secondary="#7B7569",
    line_contour="#CBC5B6",
    signal_vermilion="#B8391E",
    signal_vermilion_soft="#D46A52",
    signal_sage="#34624B",
    signal_slate="#3A5F87",
    hatch_light="#B5AFA0",
    hatch_dark="#2E5B45",
)

PALETTES: dict[str, ThemePalette] = {
    "dark": DARK_PALETTE,
    "light": LIGHT_PALETTE,
}

FONT_DISPLAY = (
    'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, '
    '"Liberation Mono", monospace'
)
FONT_MONO = (
    'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, '
    '"Liberation Mono", monospace'
)
FONT_SANS = (
    'ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", '
    "Helvetica, Arial, sans-serif"
)

EASE_OUT = "cubic-bezier(0.16, 1, 0.3, 1)"
EASE_IN_OUT = "cubic-bezier(0.45, 0, 0.55, 1)"

MOTION = {
    "reveal": "0.75s",
    "trace_fast": "6.5s",
    "trace_mid": "8.0s",
    "trace_slow": "10.5s",
    "scan": "9.0s",
    "pulse": "6.5s",
    "orbit": "22.0s",
}


@dataclass(frozen=True)
class CanvasSpec:
    width: int
    height: int


@dataclass(frozen=True)
class NavTileSpec:
    slug: str
    label: str
    glyph: str
    accent: str
    arrow: str
    desc: str


NAV_TILES: tuple[NavTileSpec, ...] = (
    NavTileSpec(
        slug="nav-catalog",
        label="SKILLS CATALOG",
        glyph="triangle",
        accent="vermilion",
        arrow="↓",
        desc="Jump to the CyberSec-Skills catalog section.",
    ),
    NavTileSpec(
        slug="nav-quickstart",
        label="QUICK START",
        glyph="square",
        accent="primary",
        arrow="↓",
        desc="Jump to the CyberSec-Skills installation and quick start guide.",
    ),
    NavTileSpec(
        slug="nav-blog",
        label="READ BLOG POST",
        glyph="circle",
        accent="sage",
        arrow="↗",
        desc="Read Agent Skills for Defensive Automation on nlx64.github.io.",
    ),
    NavTileSpec(
        slug="nav-standard",
        label="AGENTSKILLS.IO",
        glyph="diamond",
        accent="slate",
        arrow="↗",
        desc="Visit the Agent Skills open standard specification.",
    ),
    NavTileSpec(
        slug="nav-profile",
        label="NLX64 PROFILE",
        glyph="diamond",
        accent="vermilion",
        arrow="↗",
        desc="Visit Nathan Ferreira's GitHub profile (@NLx64).",
    ),
    NavTileSpec(
        slug="nav-lab",
        label="RESEARCH LAB",
        glyph="triangle",
        accent="sage",
        arrow="↗",
        desc="Explore NLx64 Research Lab at nlx64.github.io.",
    ),
    NavTileSpec(
        slug="nav-cskb",
        label="CROWDSTRIKE KB",
        glyph="square",
        accent="primary",
        arrow="↗",
        desc="Inspect the CrowdStrike Knowledge Base repository.",
    ),
    NavTileSpec(
        slug="nav-linkedin",
        label="LINKEDIN",
        glyph="circle",
        accent="slate",
        arrow="↗",
        desc="Connect with Nathan Ferreira on LinkedIn.",
    ),
)


def esc(text: str) -> str:
    return escape(text, quote=True)


def optical_text_y(center_y: float, font_size: float) -> float:
    return round(center_y + (font_size * 0.34), 2)


def grid_columns(
    total_width: int,
    padding: int,
    columns: int,
    gutter: int,
) -> list[tuple[float, float]]:
    inner = total_width - (padding * 2) - (gutter * (columns - 1))
    col_w = inner / columns
    return [
        (round(padding + idx * (col_w + gutter), 2), round(col_w, 2))
        for idx in range(columns)
    ]


def resolve_accent(palette: ThemePalette, accent: str) -> str:
    mapping = {
        "vermilion": palette.signal_vermilion,
        "sage": palette.signal_sage,
        "slate": palette.signal_slate,
        "primary": palette.ink_primary,
    }
    return mapping.get(accent, palette.signal_vermilion)


def svg_document(
    spec: CanvasSpec,
    title: str,
    desc: str,
    style_css: str,
    defs_body: str,
    body: str,
    reduced_motion_rules: str,
) -> str:
    base_css = f"""
      .t-sans {{ font-family: {FONT_SANS}; }}
      .t-display {{ font-family: {FONT_DISPLAY}; }}
      .t-mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}
      {style_css}
      @media (prefers-reduced-motion: reduce) {{
        * {{
          animation: none !important;
          transition: none !important;
        }}
        {reduced_motion_rules}
      }}
    """.strip()

    defs_block = f"  <defs>\n{defs_body}\n  </defs>\n" if defs_body else "  <defs />\n"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{spec.width}" height="{spec.height}" '
        f'viewBox="0 0 {spec.width} {spec.height}" '
        f'role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"  <desc>{esc(desc)}</desc>\n"
        f"  <style><![CDATA[\n{base_css}\n  ]]></style>\n"
        f"{defs_block}"
        f"{body}\n"
        f"</svg>\n"
    )


def plate_backdrop(spec: CanvasSpec, palette: ThemePalette) -> str:
    return (
        f'  <rect x="0" y="0" width="{spec.width}" height="{spec.height}" rx="0" '
        f'fill="{palette.bg_canvas}" />\n'
        f'  <rect x="0.5" y="0.5" width="{spec.width - 1}" height="{spec.height - 1}" rx="0" '
        f'fill="none" stroke="{palette.rule_faint}" stroke-width="1" />'
    )


def registration_marks(
    spec: CanvasSpec,
    palette: ThemePalette,
    inset: int = 12,
    radius: float = 2.6,
    arm: float = 5.0,
) -> str:
    points = (
        (inset, inset),
        (spec.width - inset, inset),
        (inset, spec.height - inset),
        (spec.width - inset, spec.height - inset),
    )
    marks: list[str] = []
    for cx, cy in points:
        marks.append(
            f'    <circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />'
        )
        marks.append(
            f'    <path d="M {cx - arm} {cy} L {cx + arm} {cy} '
            f'M {cx} {cy - arm} L {cx} {cy + arm}" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />'
        )
    return '  <g aria-hidden="true">\n' + "\n".join(marks) + "\n  </g>"


def glyph_triangle(cx: float, cy: float, size: float, fill: str) -> str:
    half = size / 2.0
    return (
        f'    <polygon points="{cx:.1f},{cy - half:.1f} '
        f'{cx + half:.1f},{cy + half:.1f} {cx - half:.1f},{cy + half:.1f}" '
        f'fill="{fill}" />'
    )


def glyph_square(cx: float, cy: float, size: float, fill: str) -> str:
    half = size / 2.0
    return (
        f'    <rect x="{cx - half:.1f}" y="{cy - half:.1f}" '
        f'width="{size:.1f}" height="{size:.1f}" rx="0" fill="{fill}" />'
    )


def glyph_circle(cx: float, cy: float, size: float, fill: str) -> str:
    return f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size / 2.0:.1f}" fill="{fill}" />'


def glyph_diamond(cx: float, cy: float, size: float, fill: str) -> str:
    half = size / 2.0
    return (
        f'    <polygon points="{cx:.1f},{cy - half:.1f} {cx + half:.1f},{cy:.1f} '
        f'{cx:.1f},{cy + half:.1f} {cx - half:.1f},{cy:.1f}" fill="{fill}" />'
    )


def glyph_by_kind(kind: str, cx: float, cy: float, size: float, fill: str) -> str:
    if kind == "triangle":
        return glyph_triangle(cx, cy, size, fill)
    if kind == "square":
        return glyph_square(cx, cy, size, fill)
    if kind == "diamond":
        return glyph_diamond(cx, cy, size, fill)
    return glyph_circle(cx, cy, size, fill)


def cad_callout(
    ax: float,
    ay: float,
    lx: float,
    ly: float,
    label: str,
    palette: ThemePalette,
    *,
    anchor: str = "start",
    delay: str = "0.2s",
    accent: str | None = None,
) -> str:
    dx = 5.0 if anchor == "start" else -5.0
    node_stroke = accent or palette.line_secondary
    return (
        f'  <g class="cad-note">\n'
        f'    <rect class="cad-anchor" x="{ax - 2.0:.1f}" y="{ay - 2.0:.1f}" '
        f'width="4.0" height="4.0" rx="0" fill="{palette.bg_canvas}" '
        f'stroke="{node_stroke}" stroke-width="0.9" style="animation-delay: {delay};" />\n'
        f'    <path class="cad-leader" d="M {ax:.1f} {ay:.1f} L {lx:.1f} {ly:.1f}" '
        f'pathLength="100" fill="none" stroke="{palette.line_secondary}" '
        f'stroke-width="0.75" stroke-dasharray="100" '
        f'style="animation-delay: {delay};" />\n'
        f'    <text class="t-mono cad-label" x="{lx + dx:.1f}" y="{ly + 3.2:.1f}" '
        f'text-anchor="{anchor}" font-size="9.8" fill="{palette.ink_secondary}" '
        f'style="animation-delay: {delay};">{esc(label)}</text>\n'
        f"  </g>"
    )


# ---------------------------------------------------------------------------
# HERO PLATE (840 x 336)
# ---------------------------------------------------------------------------


def render_hero(palette: ThemePalette) -> str:
    spec = CanvasSpec(width=840, height=336)
    theme = palette.name

    defs_body = "\n".join(
        [
            '    <clipPath id="hero-draft-zone">',
            '      <rect x="28" y="46" width="784" height="190" />',
            "    </clipPath>",
            '    <clipPath id="hero-pdf-clip">',
            '      <rect x="57" y="106" width="162" height="96" />',
            "    </clipPath>",
            f'    <linearGradient id="hero-scan-grad-{theme}" x1="0%" y1="0%" x2="0%" y2="100%">',
            f'      <stop offset="0%" stop-color="{palette.signal_vermilion}" stop-opacity="0" />',
            f'      <stop offset="100%" stop-color="{palette.signal_vermilion}" stop-opacity="0.22" />',
            "    </linearGradient>",
            f'    <pattern id="hero-hatch-sage-{theme}" width="4.5" height="4.5" '
            'patternUnits="userSpaceOnUse" patternTransform="rotate(45)">',
            f'      <line x1="0" y1="0" x2="0" y2="4.5" stroke="{palette.hatch_dark}" '
            'stroke-width="0.7" opacity="0.6" />',
            "    </pattern>",
            f'    <pattern id="hero-hatch-verm-{theme}" width="4.5" height="4.5" '
            'patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">',
            f'      <line x1="0" y1="0" x2="0" y2="4.5" stroke="{palette.signal_vermilion}" '
            'stroke-width="0.75" opacity="0.62" />',
            "    </pattern>",
        ]
    )

    style_css = f"""
      @keyframes cadLeaderWrite {{
        0% {{ stroke-dashoffset: 100; opacity: 0; }}
        100% {{ stroke-dashoffset: 0; opacity: 1; }}
      }}
      @keyframes cadLabelReveal {{
        0% {{ opacity: 0; transform: translateY(3px); }}
        100% {{ opacity: 1; transform: translateY(0px); }}
      }}
      @keyframes cadAnchorPop {{
        0% {{ opacity: 0; transform: scale(0.5); }}
        100% {{ opacity: 1; transform: scale(1); }}
      }}
      @keyframes cadOrbit {{
        0% {{ transform: rotate(0deg); }}
        100% {{ transform: rotate(360deg); }}
      }}
      @keyframes pdfScanSweep {{
        0% {{ transform: translateY(-22px); opacity: 0; }}
        10% {{ opacity: 0.92; }}
        54% {{ transform: translateY(62px); opacity: 0.95; }}
        62% {{ transform: translateY(62px); opacity: 0.95; }}
        92% {{ transform: translateY(96px); opacity: 0.72; }}
        100% {{ transform: translateY(108px); opacity: 0; }}
      }}
      @keyframes cleanPacketFlow {{
        0% {{ stroke-dashoffset: 100; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes injectAttackPulse {{
        0%, 10% {{ stroke-dashoffset: 100; opacity: 0; }}
        14% {{ opacity: 1; }}
        33% {{ stroke-dashoffset: 0; opacity: 1; }}
        39% {{ stroke-dashoffset: 0; opacity: 0.95; }}
        48%, 100% {{ stroke-dashoffset: 0; opacity: 0; }}
      }}
      @keyframes impactFrameLock {{
        0%, 31% {{ opacity: 0.36; transform: scale(0.86) rotate(0deg); }}
        34% {{ opacity: 1; transform: scale(1.22) rotate(12deg); }}
        40% {{ opacity: 0.98; transform: scale(1.12) rotate(12deg); }}
        48%, 62% {{ opacity: 0.56; transform: scale(1.0) rotate(0deg); }}
        74%, 100% {{ opacity: 0.36; transform: scale(0.86) rotate(0deg); }}
      }}
      @keyframes deflectVectorBurst {{
        0%, 33% {{ stroke-dashoffset: 100; opacity: 0; }}
        36% {{ opacity: 1; }}
        52% {{ stroke-dashoffset: 0; opacity: 0.96; }}
        68% {{ stroke-dashoffset: 0; opacity: 0.35; }}
        80%, 100% {{ stroke-dashoffset: 0; opacity: 0; }}
      }}
      @keyframes injectTagFlash {{
        0%, 36% {{ opacity: 0.58; }}
        44%, 60% {{ opacity: 1; }}
        76%, 100% {{ opacity: 0.58; }}
      }}
      @keyframes hitlGatePulse {{
        0%, 42% {{ opacity: 0.32; transform: scale(0.84); }}
        54%, 64% {{ opacity: 1; transform: scale(1.18); }}
        76% {{ opacity: 0.65; transform: scale(1.0); }}
        100% {{ opacity: 0.32; transform: scale(0.84); }}
      }}
      @keyframes livePulse {{
        0%, 100% {{ opacity: 0.45; }}
        50% {{ opacity: 1; }}
      }}
      .cad-leader {{
        stroke-dashoffset: 100;
        opacity: 0;
        animation: cadLeaderWrite 0.85s {EASE_OUT} forwards;
      }}
      .cad-label {{
        transform-box: fill-box;
        transform-origin: left center;
        opacity: 0;
        animation: cadLabelReveal 0.65s {EASE_OUT} forwards;
      }}
      .cad-anchor {{
        transform-box: fill-box;
        transform-origin: center center;
        opacity: 0;
        animation: cadAnchorPop 0.45s {EASE_OUT} forwards;
      }}
      .cad-orbit-ring {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: cadOrbit {MOTION["orbit"]} linear infinite;
      }}
      .hero-pdf-sweep {{
        transform-box: fill-box;
        transform-origin: center top;
        animation: pdfScanSweep {MOTION["scan"]} {EASE_IN_OUT} infinite;
      }}
      .hero-packet-a {{
        animation: cleanPacketFlow {MOTION["trace_fast"]} linear infinite;
      }}
      .hero-packet-b {{
        animation: cleanPacketFlow {MOTION["trace_mid"]} linear -2.1s infinite;
      }}
      .hero-packet-c {{
        animation: cleanPacketFlow {MOTION["trace_slow"]} linear -4.0s infinite;
      }}
      .hero-inject-pulse {{
        animation: injectAttackPulse {MOTION["scan"]} {EASE_OUT} infinite;
      }}
      .impact-reticle {{
        transform-box: fill-box;
        transform-origin: center center;
        opacity: 0.36;
        animation: impactFrameLock {MOTION["scan"]} {EASE_OUT} infinite;
      }}
      .hero-deflect-spark {{
        animation: deflectVectorBurst {MOTION["scan"]} {EASE_OUT} infinite;
      }}
      .inject-badge-group {{
        animation: injectTagFlash {MOTION["scan"]} {EASE_IN_OUT} infinite;
      }}
      .hitl-gate-ring {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: hitlGatePulse {MOTION["scan"]} {EASE_IN_OUT} infinite;
      }}
      .live-dot {{
        animation: livePulse {MOTION["pulse"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .cad-leader,
        .cad-label,
        .cad-anchor,
        .inject-badge-group,
        .live-dot {
          opacity: 1 !important;
          stroke-dashoffset: 0 !important;
          transform: none !important;
        }
        .hero-packet-a,
        .hero-packet-b,
        .hero-packet-c {
          stroke-dasharray: none !important;
          stroke-dashoffset: 0 !important;
          opacity: 0.85 !important;
        }
        .hero-inject-pulse,
        .hero-deflect-spark {
          stroke-dashoffset: 0 !important;
          opacity: 0.78 !important;
        }
        .impact-reticle {
          opacity: 0.85 !important;
          transform: none !important;
        }
        .hitl-gate-ring,
        .cad-orbit-ring {
          opacity: 0.75 !important;
          transform: none !important;
        }
        .hero-pdf-sweep {
          transform: translateY(58px) !important;
          opacity: 0.48 !important;
        }
    """.strip()

    # Header bar
    tag_y = 17.0
    tag_h = 20.0
    tag_cy = tag_y + tag_h / 2.0
    tag_text_y = optical_text_y(tag_cy, 10.0)
    header_svg = "\n".join(
        [
            '  <g aria-label="Plate Header">',
            f'    <text x="28" y="30" class="t-mono" font-size="9.5" '
            f'letter-spacing="0.35" fill="{palette.ink_callout}">'
            "FIG. 01\u00a0·\u00a0AGENTSKILLS.IO OPEN STANDARD</text>",
            f'    <text x="420" y="32" text-anchor="middle" class="t-display" '
            f'font-size="16" font-weight="700" letter-spacing="4.6" '
            f'fill="{palette.ink_primary}">CYBERSEC-SKILLS</text>',
            f'    <rect x="682" y="{tag_y:.1f}" width="72" height="{tag_h:.1f}" rx="3" '
            f'fill="none" stroke="{palette.rule_subtle}" stroke-width="0.85" />',
            f'    <text x="718" y="{tag_text_y:.1f}" text-anchor="middle" class="t-mono" '
            f'font-size="10" fill="{palette.ink_secondary}">[AI × SEC]</text>',
            f'    <rect x="760" y="{tag_y:.1f}" width="52" height="{tag_h:.1f}" rx="3" '
            f'fill="none" stroke="{palette.rule_subtle}" stroke-width="0.85" />',
            f'    <text x="786" y="{tag_text_y:.1f}" text-anchor="middle" class="t-mono" '
            f'font-size="10" fill="{palette.ink_secondary}">[MIT]</text>',
            "  </g>",
        ]
    )

    # Background drafting axes
    ix, iy = 415.0, 146.0
    orbit_r = 66.0
    ticks = [
        f'      <line x1="{tx}" y1="144.2" x2="{tx}" y2="147.8" '
        f'stroke="{palette.line_contour}" stroke-width="0.5" opacity="0.65" />'
        for tx in range(52, 796, 48)
    ]
    axes_svg = "\n".join(
        [
            '  <g clip-path="url(#hero-draft-zone)" aria-hidden="true">',
            f'    <circle cx="{ix:.1f}" cy="{iy:.1f}" r="126" fill="none" '
            f'stroke="{palette.line_contour}" stroke-width="0.55" stroke-dasharray="3 5" />',
            f'    <circle cx="{ix:.1f}" cy="{iy:.1f}" r="94" fill="none" '
            f'stroke="{palette.line_contour}" stroke-width="0.55" stroke-dasharray="3 5" />',
            f'    <line x1="40" y1="{iy:.1f}" x2="800" y2="{iy:.1f}" '
            f'stroke="{palette.line_contour}" stroke-width="0.5" opacity="0.55" />',
            f'    <line x1="{ix:.1f}" y1="48" x2="{ix:.1f}" y2="234" '
            f'stroke="{palette.line_contour}" stroke-width="0.5" opacity="0.55" />',
            *ticks,
            '    <g class="cad-orbit-ring">',
            f'      <circle cx="{ix:.1f}" cy="{iy:.1f}" r="{orbit_r:.1f}" fill="none" '
            f'stroke="{palette.line_secondary}" stroke-width="0.65" '
            'stroke-dasharray="4 6" stroke-opacity="0.68" />',
            f'      <path d="M {ix:.1f} {iy - orbit_r - 4:.1f} L {ix:.1f} {iy - orbit_r + 4:.1f} '
            f'M {ix:.1f} {iy + orbit_r - 4:.1f} L {ix:.1f} {iy + orbit_r + 4:.1f} '
            f'M {ix - orbit_r - 4:.1f} {iy:.1f} L {ix - orbit_r + 4:.1f} {iy:.1f} '
            f'M {ix + orbit_r - 4:.1f} {iy:.1f} L {ix + orbit_r + 4:.1f} {iy:.1f}" '
            f'stroke="{palette.line_secondary}" stroke-width="0.8" stroke-opacity="0.8" />',
            "    </g>",
            "  </g>",
        ]
    )

    # Left: Suspicious Artifact / PDF Object Tree
    pdf_rows = [
        (122.0, "HEADER", "OBJ 1", palette.ink_secondary, palette.ink_callout, False),
        (143.0, "STREAM", "FLATE", palette.ink_secondary, palette.ink_callout, False),
        (164.0, "/JS", "OBFUSC", palette.signal_vermilion, palette.signal_vermilion, True),
        (185.0, "/AA", "AUTO", palette.signal_vermilion, palette.signal_vermilion_soft, True),
    ]
    pdf_row_markup: list[str] = [
        f'    <line x1="67" y1="112" x2="67" y2="184" stroke="{palette.line_secondary}" stroke-width="0.75" />',
    ]
    for ry, key_lbl, meta_lbl, key_col, meta_col, is_hot in pdf_rows:
        pdf_row_markup.append(
            f'    <line x1="67" y1="{ry - 3.0:.1f}" x2="73" y2="{ry - 3.0:.1f}" '
            f'stroke="{palette.signal_vermilion if is_hot else palette.line_secondary}" stroke-width="0.75" />'
        )
        if is_hot:
            stroke_style = (
                f'stroke="{palette.signal_vermilion}" stroke-width="0.85"'
                if key_lbl == "/JS"
                else f'stroke="{palette.signal_vermilion_soft}" stroke-width="0.75" stroke-dasharray="2.5 2"'
            )
            pdf_row_markup.append(
                f'    <rect x="74" y="{ry - 11.5:.1f}" width="138" height="17" rx="0" '
                f'fill="{palette.bg_canvas}" fill-opacity="0.72" {stroke_style} />'
            )
        weight = "700" if is_hot else "500"
        pdf_row_markup.append(
            f'    <text x="79" y="{ry:.1f}" class="t-mono" font-size="9.8" font-weight="{weight}" '
            f'fill="{key_col}">{esc(key_lbl)}</text>'
        )
        if key_lbl == "STREAM":
            pdf_row_markup.append(
                f'    <rect x="128" y="{ry - 7.5:.1f}" width="36" height="8" rx="0" '
                f'fill="url(#hero-hatch-sage-{theme})" stroke="{palette.line_secondary}" stroke-width="0.55" />'
            )
        pdf_row_markup.append(
            f'    <text x="208" y="{ry:.1f}" text-anchor="end" class="t-mono" font-size="9.5" '
            f'fill="{meta_col}">{esc(meta_lbl)}</text>'
        )

    artifact_svg = "\n".join(
        [
            '  <g aria-label="Suspicious PDF Artifact Wireframe">',
            f'    <rect x="62" y="94" width="164" height="114" rx="0" '
            f'fill="url(#hero-hatch-sage-{theme})" opacity="0.32" '
            f'stroke="{palette.line_contour}" stroke-width="0.75" stroke-dasharray="3 3" />',
            f'    <path d="M 56 88 L 204 88 L 220 104 L 220 202 L 56 202 Z" '
            f'fill="{palette.bg_plate}" fill-opacity="0.96" stroke="{palette.line_primary}" stroke-width="1.0" />',
            f'    <path d="M 204 88 L 204 104 L 220 104" fill="none" '
            f'stroke="{palette.line_secondary}" stroke-width="0.85" />',
            f'    <line x1="56" y1="106" x2="220" y2="106" stroke="{palette.rule_subtle}" stroke-width="0.75" />',
            f'    <text x="64" y="100.5" class="t-mono" font-size="9.5" font-weight="600" '
            f'letter-spacing="0.5" fill="{palette.ink_muted}">PDF OBJECT TREE</text>',
            *pdf_row_markup,
            '    <g clip-path="url(#hero-pdf-clip)" aria-hidden="true">',
            '      <g class="hero-pdf-sweep">',
            f'        <rect x="57" y="-22" width="162" height="22" fill="url(#hero-scan-grad-{theme})" />',
            f'        <line x1="57" y1="0" x2="219" y2="0" stroke="{palette.signal_vermilion}" '
            'stroke-width="1.15" stroke-opacity="0.86" />',
            "      </g>",
            "    </g>",
            f'    <text x="138" y="220" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'letter-spacing="0.5" fill="{palette.ink_callout}">UNTRUSTED ARTIFACT</text>',
            "  </g>",
        ]
    )

    # Signal traces between Artifact and Sandbox + Injection Deflection
    left_bus_svg = "\n".join(
        [
            '  <g aria-label="Artifact Signal Channels">',
            # Clean structural AST channel into Sandbox
            f'    <path d="M 220 128 L 328 128" fill="none" stroke="{palette.line_secondary}" '
            'stroke-width="0.95" stroke-opacity="0.65" />',
            f'    <path class="hero-packet-a" d="M 220 128 L 328 128" pathLength="100" '
            f'fill="none" stroke="{palette.signal_sage}" stroke-width="1.85" '
            'stroke-dasharray="16 84" />',
            f'    <rect x="218" y="126" width="4" height="4" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{palette.signal_sage}" stroke-width="0.9" />',
            # Adversarial prompt-injection attack vector from /JS
            f'    <path d="M 220 164 L 310 164" fill="none" stroke="{palette.signal_vermilion_soft}" '
            'stroke-width="1.0" stroke-dasharray="3 2.5" stroke-opacity="0.72" />',
            f'    <path class="hero-inject-pulse" d="M 220 164 L 310 164" pathLength="100" '
            f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="2.1" '
            'stroke-dasharray="28 72" />',
            f'    <rect x="218" y="162" width="4" height="4" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{palette.signal_vermilion}" stroke-width="1.0" />',
            # Deflected prompt-injection bounce trajectory
            f'    <path d="M 310 166 L 284 195 L 266 208" fill="none" '
            f'stroke="{palette.signal_vermilion_soft}" stroke-width="0.9" stroke-dasharray="2.5 2.5" />',
            f'    <path class="hero-deflect-spark" d="M 310 166 L 284 195 L 266 208" pathLength="100" '
            f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.8" '
            'stroke-dasharray="32 68" />',
            '    <g class="inject-badge-group">',
            f'      <rect x="216" y="209" width="68" height="16" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{palette.signal_vermilion}" stroke-width="0.95" />',
            f'      <text x="250" y="220.4" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'font-weight="700" fill="{palette.signal_vermilion}">INJECT ✕</text>',
            "    </g>",
            "  </g>",
        ]
    )

    # Center: Agent Skill Sandbox + Vermilion Firewall + Sage HITL Approval Gate
    ix_hit, iy_hit = 315.0, 164.0
    sandbox_svg = "\n".join(
        [
            '  <g aria-label="Agent Skill Sandbox and Guardrail Gates">',
            # Left Vermilion Prompt-Injection Firewall Gate
            f'    <rect x="311" y="88" width="8" height="114" rx="0" '
            f'fill="url(#hero-hatch-verm-{theme})" stroke="{palette.signal_vermilion}" stroke-width="1.15" />',
            # Hitstop impact-frame lock reticle at injection bounce point
            '    <g class="impact-reticle">',
            f'      <circle cx="{ix_hit:.1f}" cy="{iy_hit:.1f}" r="11.5" fill="none" '
            f'stroke="{palette.signal_vermilion}" stroke-width="1.05" stroke-dasharray="3 2.5" />',
            f'      <path d="M {ix_hit - 8:.1f} {iy_hit - 4:.1f} L {ix_hit - 8:.1f} {iy_hit - 8:.1f} L {ix_hit - 4:.1f} {iy_hit - 8:.1f} '
            f'M {ix_hit + 4:.1f} {iy_hit - 8:.1f} L {ix_hit + 8:.1f} {iy_hit - 8:.1f} L {ix_hit + 8:.1f} {iy_hit - 4:.1f} '
            f'M {ix_hit + 8:.1f} {iy_hit + 4:.1f} L {ix_hit + 8:.1f} {iy_hit + 8:.1f} L {ix_hit + 4:.1f} {iy_hit + 8:.1f} '
            f'M {ix_hit - 4:.1f} {iy_hit + 8:.1f} L {ix_hit - 8:.1f} {iy_hit + 8:.1f} L {ix_hit - 8:.1f} {iy_hit + 4:.1f}" '
            f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.25" />',
            f'      <circle cx="{ix_hit:.1f}" cy="{iy_hit:.1f}" r="2.2" fill="{palette.signal_vermilion}" />',
            "    </g>",
            # Central Agent Skill Sandbox Chamber
            f'    <rect x="328" y="88" width="174" height="114" rx="0" '
            f'fill="{palette.bg_plate}" stroke="{palette.line_primary}" stroke-width="1.05" />',
            f'    <rect x="332" y="92" width="166" height="106" rx="0" '
            f'fill="none" stroke="{palette.rule_subtle}" stroke-width="0.7" />',
            f'    <text x="415" y="104.5" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'font-weight="700" letter-spacing="0.75" fill="{palette.ink_secondary}">'
            "AGENT SKILL SANDBOX</text>",
            f'    <line x1="332" y1="110" x2="498" y2="110" stroke="{palette.rule_subtle}" stroke-width="0.75" />',
            # Core SKILL.md schematic box
            f'    <rect x="342" y="118" width="146" height="44" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{palette.rule_strong}" stroke-width="0.9" />',
            f'    <rect x="342" y="118" width="3" height="44" rx="0" fill="{palette.signal_sage}" />',
            f'    <text x="417" y="137" text-anchor="middle" class="t-mono" font-size="13" '
            f'font-weight="700" letter-spacing="0.8" fill="{palette.ink_primary}">SKILL.md</text>',
            f'    <text x="417" y="153" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'letter-spacing="0.45" fill="{palette.ink_muted}">YAML + GUARDRAILS</text>',
            # Lower dual-control strip inside chamber
            f'    <rect x="342" y="170" width="68" height="20" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{palette.rule_subtle}" stroke-width="0.8" />',
            f'    <circle cx="352" cy="180" r="2.0" fill="{palette.signal_slate}" />',
            f'    <text x="380" y="183.4" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'fill="{palette.ink_secondary}">SCHEMA</text>',
            f'    <line x1="410" y1="180" x2="420" y2="180" stroke="{palette.line_secondary}" stroke-width="0.85" />',
            f'    <rect x="420" y="170" width="68" height="20" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{palette.rule_subtle}" stroke-width="0.8" />',
            f'    <circle class="live-dot" cx="430" cy="180" r="2.0" fill="{palette.signal_sage}" />',
            f'    <text x="458" y="183.4" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'fill="{palette.ink_secondary}">VERIFY</text>',
            # Internal bridge from chamber to approval gate
            f'    <line x1="502" y1="146" x2="510" y2="146" stroke="{palette.signal_sage}" stroke-width="1.2" />',
            # Right Sage HITL Approval Gate
            f'    <rect x="510" y="88" width="8" height="114" rx="0" '
            f'fill="url(#hero-hatch-sage-{theme})" stroke="{palette.signal_sage}" stroke-width="1.15" />',
            f'    <circle class="hitl-gate-ring" cx="514" cy="146" r="10.5" fill="none" '
            f'stroke="{palette.signal_sage}" stroke-width="1.15" />',
            f'    <circle cx="514" cy="146" r="2.3" fill="{palette.signal_sage}" />',
            f'    <rect x="484" y="209" width="60" height="16" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{palette.signal_sage}" stroke-width="0.95" />',
            f'    <text x="514" y="220.4" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'font-weight="700" fill="{palette.signal_sage}">HITL ✓</text>',
            "  </g>",
        ]
    )

    # Right: Agent Harnesses Fan-Out (CLAUDE CODE, CODEX, COPILOT)
    agent_targets = [
        (89.0, "01", "CLAUDE CODE", palette.signal_sage, "M 518 146 L 574 146 L 574 104 L 622 104", "hero-packet-a"),
        (131.0, "02", "CODEX", palette.ink_primary, "M 518 146 L 622 146", "hero-packet-b"),
        (173.0, "03", "COPILOT", palette.signal_slate, "M 518 146 L 574 146 L 574 188 L 622 188", "hero-packet-c"),
    ]
    right_parts: list[str] = ['  <g aria-label="Verified Agent Harnesses">']
    for ty, idx_lbl, name, accent_col, path_d, pkt_cls in agent_targets:
        right_parts.append(
            f'    <path d="{path_d}" fill="none" stroke="{palette.line_secondary}" '
            'stroke-width="0.9" stroke-opacity="0.62" />'
        )
        right_parts.append(
            f'    <path class="{pkt_cls}" d="{path_d}" pathLength="100" fill="none" '
            f'stroke="{accent_col}" stroke-width="1.75" stroke-dasharray="15 85" />'
        )
    right_parts.append(
        f'    <rect x="572" y="144" width="4" height="4" rx="0" '
        f'fill="{palette.bg_canvas}" stroke="{palette.signal_sage}" stroke-width="0.95" />'
    )
    for ty, idx_lbl, name, accent_col, _, _ in agent_targets:
        cy = ty + 15.0
        text_y = optical_text_y(cy, 10.5)
        right_parts.append(
            f'    <rect x="622" y="{ty:.1f}" width="174" height="30" rx="0" '
            f'fill="{palette.bg_plate}" stroke="{palette.rule_strong}" stroke-width="0.9" />'
        )
        right_parts.append(
            f'    <rect x="622" y="{ty:.1f}" width="3" height="30" rx="0" fill="{accent_col}" />'
        )
        right_parts.append(
            f'    <text x="634" y="{text_y:.1f}" class="t-mono" font-size="9.5" '
            f'fill="{palette.ink_muted}">{idx_lbl}</text>'
        )
        right_parts.append(
            f'    <text x="655" y="{text_y:.1f}" class="t-mono" font-size="10.5" '
            f'font-weight="700" letter-spacing="0.7" fill="{palette.ink_primary}">{esc(name)}</text>'
        )
        dot_cls = ' class="live-dot"' if idx_lbl == "01" else ""
        right_parts.append(
            f'    <circle{dot_cls} cx="783" cy="{cy:.1f}" r="2.2" fill="{accent_col}" />'
        )
    right_parts.append(
        f'    <text x="709" y="220" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.5" fill="{palette.ink_callout}">VERIFIED TRIAGE OUTPUT</text>'
    )
    right_parts.append("  </g>")
    right_svg = "\n".join(right_parts)

    # Progressive-disclosure CAD Callouts
    callouts_svg = "\n".join(
        [
            cad_callout(
                74.0,
                88.0,
                88.0,
                61.0,
                "A-01  Artifact parser",
                palette,
                anchor="start",
                delay="0.2s",
            ),
            cad_callout(
                315.0,
                88.0,
                327.0,
                61.0,
                "G-02  Prompt-injection gate",
                palette,
                anchor="start",
                delay="0.55s",
                accent=palette.signal_vermilion,
            ),
            cad_callout(
                514.0,
                88.0,
                530.0,
                61.0,
                "H-03  Human approval gate",
                palette,
                anchor="start",
                delay="0.9s",
                accent=palette.signal_sage,
            ),
        ]
    )

    # Bottom Editorial Manifesto
    legend_y = 314.0
    glyph_cy = legend_y - 3.6
    editorial_svg = "\n".join(
        [
            f'  <line x1="28" y1="240" x2="812" y2="240" '
            f'stroke="{palette.rule_faint}" stroke-width="0.65" />',
            '  <g aria-label="Editorial Manifesto">',
            f'    <text x="28" y="266" class="t-mono" font-size="14.5" '
            f'fill="{palette.ink_primary}">'
            "Reusable AI Agent Skills for defensive security operations.</text>",
            f'    <text x="28" y="288" class="t-mono" font-size="14.5" '
            f'fill="{palette.ink_primary}">'
            "Open-standard workflows built for analysts — with guardrails first.</text>",
            f'    <text x="28" y="{legend_y:.1f}" class="t-mono" font-size="10" '
            f'fill="{palette.ink_muted}">'
            "NLx64 Research Lab · Compatible with Claude Code · Codex · Copilot</text>",
            "  </g>",
            '  <g aria-label="Domain Legend">',
            glyph_triangle(582.0, glyph_cy, 6.5, palette.signal_vermilion),
            f'    <text x="590" y="{legend_y:.1f}" class="t-mono" font-size="10.5" '
            f'fill="{palette.ink_secondary}">Triage</text>',
            glyph_square(652.0, glyph_cy, 6.5, palette.ink_primary),
            f'    <text x="660" y="{legend_y:.1f}" class="t-mono" font-size="10.5" '
            f'fill="{palette.ink_secondary}">Agents</text>',
            glyph_circle(724.0, glyph_cy, 6.5, palette.signal_sage),
            f'    <text x="732" y="{legend_y:.1f}" class="t-mono" font-size="10.5" '
            f'fill="{palette.ink_secondary}">Guardrails</text>',
            "  </g>",
        ]
    )

    body = "\n".join(
        [
            plate_backdrop(spec, palette),
            registration_marks(spec, palette, inset=12),
            header_svg,
            axes_svg,
            artifact_svg,
            left_bus_svg,
            sandbox_svg,
            right_svg,
            callouts_svg,
            editorial_svg,
        ]
    )

    return svg_document(
        spec=spec,
        title="CyberSec-Skills — Defensive AI Agent Skills Architecture",
        desc=(
            "Architectural CAD blueprint showing a suspicious PDF object tree feeding into "
            "an Agent Skill Sandbox with a vermilion prompt-injection firewall gate and "
            "sage human-in-the-loop approval gate routing verified triage outputs to "
            "Claude Code, Codex, and Copilot."
        ),
        style_css=style_css,
        defs_body=defs_body,
        body=body,
        reduced_motion_rules=reduced_motion_rules,
    )


# ---------------------------------------------------------------------------
# ARCHITECTURE TRIPTYCH (840 x 278)
# ---------------------------------------------------------------------------


def _render_panel_pdf_triage(palette: ThemePalette) -> str:
    theme = palette.name
    parts: list[str] = []

    # Subtle background architectural grid
    for gx in range(28, 252, 28):
        parts.append(
            f'      <line x1="{gx}" y1="0" x2="{gx}" y2="168" '
            f'stroke="{palette.line_contour}" stroke-width="0.45" opacity="0.55" />'
        )
    for gy in range(28, 168, 28):
        parts.append(
            f'      <line x1="0" y1="{gy}" x2="252" y2="{gy}" '
            f'stroke="{palette.line_contour}" stroke-width="0.45" opacity="0.55" />'
        )

    # Stacked PDF object layers OBJ 1..N
    layers = [
        (16.0, "OBJ 1", "HDR", False),
        (44.0, "OBJ 2", "STM", False),
        (72.0, "OBJ 3", "/JS", True),
        (100.0, "OBJ 4", "/AA", True),
        (128.0, "OBJ N", "EOF", False),
    ]
    for ly, obj_id, obj_tag, is_hot in layers:
        stroke_col = palette.signal_vermilion if is_hot else palette.line_secondary
        fill_col = palette.bg_canvas if is_hot else palette.bg_plate
        parts.append(
            f'      <rect x="16" y="{ly:.1f}" width="128" height="20" rx="0" '
            f'fill="{fill_col}" stroke="{stroke_col}" stroke-width="{1.0 if is_hot else 0.75}" />'
        )
        parts.append(
            f'      <rect x="16" y="{ly:.1f}" width="3" height="20" rx="0" '
            f'fill="{palette.signal_vermilion if is_hot else palette.rule_strong}" />'
        )
        parts.append(
            f'      <text x="26" y="{ly + 13.4:.1f}" class="t-mono" font-size="9.5" '
            f'font-weight="{700 if is_hot else 500}" '
            f'fill="{palette.ink_primary if is_hot else palette.ink_secondary}">{obj_id}</text>'
        )
        # Structural density bars
        bar_w = 34 if is_hot else 24
        parts.append(
            f'      <rect x="74" y="{ly + 6.5:.1f}" width="{bar_w}" height="6.5" rx="0" '
            f'fill="url(#arch-hatch-{theme})" stroke="{stroke_col}" stroke-width="0.5" />'
        )
        parts.append(
            f'      <text x="138" y="{ly + 13.4:.1f}" text-anchor="end" class="t-mono" '
            f'font-size="9.5" font-weight="{700 if is_hot else 400}" '
            f'fill="{palette.signal_vermilion if is_hot else palette.ink_callout}">{obj_tag}</text>'
        )

    # Connector lines from OBJ 3 and OBJ 4 to lock reticle
    lx, ly = 198.0, 92.0
    parts.append(
        f'      <path d="M 144 82 L 166 82 L 180 92 L {lx:.1f} {ly:.1f}" fill="none" '
        f'stroke="{palette.signal_vermilion_soft}" stroke-width="0.9" />'
    )
    parts.append(
        f'      <path class="arch-trace arch-trace-fast" d="M 144 82 L 166 82 L 180 92 L {lx:.1f} {ly:.1f}" '
        f'pathLength="100" fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.75" '
        'stroke-dasharray="22 78" />'
    )
    parts.append(
        f'      <path d="M 144 110 L 166 110 L 180 92" fill="none" '
        f'stroke="{palette.signal_vermilion_soft}" stroke-width="0.85" stroke-dasharray="2.5 2.5" />'
    )

    # Vertical structural scan sweep across OBJ 1..N
    parts.append('      <g class="arch-pdf-sweep">')
    parts.append(
        f'        <rect x="14" y="-26" width="132" height="26" fill="url(#arch-sweep-{theme})" />'
    )
    parts.append(
        f'        <line x1="14" y1="0" x2="146" y2="0" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.25" stroke-opacity="0.88" />'
    )
    parts.append("      </g>")

    # Vermilion evasion lock reticle
    parts.append(
        f'      <circle cx="{lx:.1f}" cy="{ly:.1f}" r="22.0" fill="none" '
        f'stroke="{palette.signal_vermilion_soft}" stroke-width="0.75" stroke-dasharray="3 3.5" />'
    )
    parts.append(
        f'      <circle class="arch-lock-ring" cx="{lx:.1f}" cy="{ly:.1f}" r="14.0" '
        f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.2" />'
    )
    parts.append('      <g class="arch-lock-brackets">')
    parts.append(
        f'        <path d="M {lx - 11:.1f} {ly - 6:.1f} L {lx - 11:.1f} {ly - 11:.1f} L {lx - 6:.1f} {ly - 11:.1f} '
        f'M {lx + 6:.1f} {ly - 11:.1f} L {lx + 11:.1f} {ly - 11:.1f} L {lx + 11:.1f} {ly - 6:.1f} '
        f'M {lx + 11:.1f} {ly + 6:.1f} L {lx + 11:.1f} {ly + 11:.1f} L {lx + 6:.1f} {ly + 11:.1f} '
        f'M {lx - 6:.1f} {ly + 11:.1f} L {lx - 11:.1f} {ly + 11:.1f} L {lx - 11:.1f} {ly + 6:.1f}" '
        f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.2" />'
    )
    parts.append("      </g>")
    parts.append(
        f'      <circle cx="{lx:.1f}" cy="{ly:.1f}" r="2.2" fill="{palette.signal_vermilion}" />'
    )

    # Lock labels
    parts.append(
        f'      <rect x="162" y="22" width="72" height="17" rx="0" '
        f'fill="{palette.bg_canvas}" stroke="{palette.rule_subtle}" stroke-width="0.8" />'
    )
    parts.append(
        f'      <text x="198" y="33.8" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'fill="{palette.ink_secondary}">AV 0/63</text>'
    )
    parts.append(
        f'      <rect x="153" y="130" width="90" height="18" rx="0" '
        f'fill="{palette.bg_canvas}" stroke="{palette.signal_vermilion}" stroke-width="0.9" />'
    )
    parts.append(
        f'      <text x="198" y="142.3" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'font-weight="700" fill="{palette.signal_vermilion}">EVASION LOCK</text>'
    )

    return "\n".join(parts)


def _render_panel_harnesses(palette: ThemePalette) -> str:
    parts: list[str] = []

    # Subtle architectural background blocks (matching NLx64 Agentic AI blueprint feel)
    bg_blocks = (
        (10, 10, 22, 14), (38, 10, 26, 14), (70, 10, 20, 14), (98, 10, 24, 18),
        (10, 134, 24, 18), (40, 134, 30, 18), (76, 134, 24, 18), (106, 134, 24, 18),
    )
    for bx, by, bw, bh in bg_blocks:
        parts.append(
            f'      <rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="0" '
            f'fill="none" stroke="{palette.line_contour}" stroke-width="0.6" opacity="0.72" />'
        )

    # Central/Left agentskills.io SKILL.md Hub
    parts.append(
        f'      <rect x="16" y="54" width="86" height="58" rx="0" '
        f'fill="{palette.bg_canvas}" stroke="{palette.line_primary}" stroke-width="1.05" />'
    )
    parts.append(
        f'      <rect x="16" y="54" width="86" height="3" rx="0" fill="{palette.signal_sage}" />'
    )
    parts.append(
        f'      <text x="59" y="79" text-anchor="middle" class="t-mono" font-size="11.5" '
        f'font-weight="700" fill="{palette.ink_primary}">SKILL.md</text>'
    )
    parts.append(
        f'      <text x="59" y="96" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'fill="{palette.ink_muted}">YAML + MD</text>'
    )

    # Orthogonal dispatch buses to CLAUDE, CODEX, COPILOT
    targets = [
        (20.0, "CLAUDE", palette.signal_vermilion, "M 102 83 L 128 83 L 128 35 L 154 35", "arch-trace-fast", "0s"),
        (68.0, "CODEX", palette.signal_sage, "M 102 83 L 154 83", "arch-trace-mid", "-2.2s"),
        (116.0, "COPILOT", palette.signal_slate, "M 102 83 L 128 83 L 128 131 L 154 131", "arch-trace-slow", "-4.5s"),
    ]
    for ty, name, accent, path_d, trace_cls, delay in targets:
        parts.append(
            f'      <path d="{path_d}" fill="none" stroke="{palette.line_secondary}" '
            'stroke-width="0.9" stroke-opacity="0.65" />'
        )
        parts.append(
            f'      <path class="arch-trace {trace_cls}" d="{path_d}" pathLength="100" '
            f'fill="none" stroke="{accent}" stroke-width="1.8" stroke-dasharray="18 82" '
            f'style="animation-delay: {delay};" />'
        )
    parts.append(
        f'      <rect x="125.5" y="80.5" width="5" height="5" rx="0" '
        f'fill="{palette.bg_plate}" stroke="{palette.ink_primary}" stroke-width="1.0" />'
    )

    for ty, name, accent, _, _, _ in targets:
        parts.append(
            f'      <rect x="154" y="{ty:.1f}" width="82" height="30" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{palette.rule_strong}" stroke-width="0.9" />'
        )
        parts.append(
            f'      <rect x="154" y="{ty:.1f}" width="3" height="30" rx="0" fill="{accent}" />'
        )
        parts.append(
            f'      <text x="166" y="{ty + 18.4:.1f}" class="t-mono" font-size="10.2" '
            f'font-weight="700" letter-spacing="0.6" fill="{palette.ink_primary}">{name}</text>'
        )
        parts.append(
            f'      <circle class="arch-live-dot" cx="226" cy="{ty + 15.0:.1f}" r="2.1" fill="{accent}" />'
        )

    return "\n".join(parts)


def _render_panel_guardrails(palette: ThemePalette) -> str:
    parts: list[str] = []
    cx, cy = 53.0, 84.0

    # Crosshair datum lines
    parts.append(
        f'      <line x1="10" y1="{cy:.1f}" x2="100" y2="{cy:.1f}" '
        f'stroke="{palette.line_contour}" stroke-width="0.55" />'
    )
    parts.append(
        f'      <line x1="{cx:.1f}" y1="22" x2="{cx:.1f}" y2="146" '
        f'stroke="{palette.line_contour}" stroke-width="0.55" />'
    )

    # Rotating outer calibration ring
    parts.append('      <g class="arch-orbit-ring">')
    parts.append(
        f'        <circle cx="{cx:.1f}" cy="{cy:.1f}" r="40.0" fill="none" '
        f'stroke="{palette.line_secondary}" stroke-width="0.7" stroke-dasharray="4 5" />'
    )
    parts.append(
        f'        <path d="M {cx:.1f} {cy - 44:.1f} L {cx:.1f} {cy - 37:.1f} '
        f'M {cx:.1f} {cy + 37:.1f} L {cx:.1f} {cy + 44:.1f}" '
        f'stroke="{palette.line_secondary}" stroke-width="0.85" />'
    )
    parts.append("      </g>")

    # Pulsing Sage outer defensive boundary arc
    parts.append(
        f'      <path class="arch-guard-sage" d="M {cx - 25:.1f} {cy - 21:.1f} '
        f'A 33 33 0 1 1 {cx - 25:.1f} {cy + 21:.1f}" fill="none" '
        f'stroke="{palette.signal_sage}" stroke-width="2.1" />'
    )
    # Pulsing Vermilion inner injection-firewall arc
    parts.append(
        f'      <path class="arch-guard-verm" d="M {cx - 11:.1f} {cy - 17:.1f} '
        f'A 21 21 0 1 0 {cx - 11:.1f} {cy + 17:.1f}" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.8" />'
    )
    # Central core diamond
    parts.append(
        f'      <polygon points="{cx:.1f},{cy - 7:.1f} {cx + 7:.1f},{cy:.1f} '
        f'{cx:.1f},{cy + 7:.1f} {cx - 7:.1f},{cy:.1f}" '
        f'fill="{palette.bg_canvas}" stroke="{palette.ink_primary}" stroke-width="1.1" />'
    )
    parts.append(
        f'      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.1" fill="{palette.signal_sage}" />'
    )

    # 3 Core Controls
    controls = [
        (22.0, "PROMPT INJECTION", palette.signal_vermilion, "M 83 58 L 99 37 L 111 37"),
        (69.0, "VERIFICATION", palette.signal_slate, "M 86 84 L 111 84"),
        (116.0, "APPROVAL GATE", palette.signal_sage, "M 83 110 L 99 131 L 111 131"),
    ]
    for cy_box, lbl, accent, rail_d in controls:
        parts.append(
            f'      <path d="{rail_d}" fill="none" stroke="{palette.line_secondary}" '
            'stroke-width="0.85" stroke-dasharray="2.5 2" />'
        )
        parts.append(
            f'      <rect x="111" y="{cy_box:.1f}" width="131" height="30" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{palette.rule_strong}" stroke-width="0.85" />'
        )
        parts.append(
            f'      <rect x="111" y="{cy_box:.1f}" width="3" height="30" rx="0" fill="{accent}" />'
        )
        parts.append(
            f'      <text x="120" y="{cy_box + 18.4:.1f}" class="t-mono" font-size="9.5" '
            f'font-weight="700" letter-spacing="0.25" fill="{palette.ink_primary}">{lbl}</text>'
        )
        parts.append(
            f'      <circle class="arch-live-dot" cx="233" cy="{cy_box + 15.0:.1f}" r="2.0" fill="{accent}" />'
        )

    parts.append(
        f'      <text x="{cx:.1f}" y="152" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'fill="{palette.ink_callout}">BOUNDARY</text>'
    )
    return "\n".join(parts)


def render_architecture(palette: ThemePalette) -> str:
    spec = CanvasSpec(width=840, height=278)
    theme = palette.name
    cols = grid_columns(spec.width, 24, 3, 18)

    defs_parts: list[str] = [
        f'    <linearGradient id="arch-sweep-{theme}" x1="0%" y1="0%" x2="0%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{palette.signal_vermilion}" stop-opacity="0" />\n'
        f'      <stop offset="100%" stop-color="{palette.signal_vermilion}" stop-opacity="0.24" />\n'
        f"    </linearGradient>",
        f'    <pattern id="arch-hatch-{theme}" width="4" height="4" '
        'patternUnits="userSpaceOnUse" patternTransform="rotate(45)">\n'
        f'      <line x1="0" y1="0" x2="0" y2="4" stroke="{palette.hatch_light}" '
        'stroke-width="0.65" opacity="0.55" />\n'
        "    </pattern>",
    ]
    for idx in range(3):
        defs_parts.append(
            f'    <clipPath id="arch-clip-{idx}-{theme}">\n'
            '      <rect x="0" y="0" width="252" height="168" />\n'
            "    </clipPath>"
        )
    defs_body = "\n".join(defs_parts)

    style_css = f"""
      @keyframes archDashFlow {{
        from {{ stroke-dashoffset: 100; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes archPdfSweep {{
        0% {{ transform: translateY(-10px); opacity: 0; }}
        10% {{ opacity: 0.95; }}
        52% {{ transform: translateY(96px); opacity: 0.95; }}
        62% {{ transform: translateY(96px); opacity: 0.95; }}
        90% {{ transform: translateY(156px); opacity: 0.72; }}
        100% {{ transform: translateY(172px); opacity: 0; }}
      }}
      @keyframes archLockRing {{
        0% {{ opacity: 0.85; transform: scale(0.78); }}
        65% {{ opacity: 0.16; transform: scale(1.38); }}
        100% {{ opacity: 0.85; transform: scale(0.78); }}
      }}
      @keyframes archLockBrackets {{
        0%, 100% {{ opacity: 0.65; transform: scale(1.1); }}
        50% {{ opacity: 1; transform: scale(0.94); }}
      }}
      @keyframes archOrbit {{
        0% {{ transform: rotate(0deg); }}
        100% {{ transform: rotate(360deg); }}
      }}
      @keyframes archArcPulse {{
        0%, 100% {{ opacity: 0.45; transform: scale(0.96); }}
        50% {{ opacity: 1; transform: scale(1.04); }}
      }}
      @keyframes archSoftPulse {{
        0%, 100% {{ opacity: 0.42; }}
        50% {{ opacity: 1; }}
      }}
      .arch-trace-fast {{
        animation: archDashFlow {MOTION["trace_fast"]} linear infinite;
      }}
      .arch-trace-mid {{
        animation: archDashFlow {MOTION["trace_mid"]} linear infinite;
      }}
      .arch-trace-slow {{
        animation: archDashFlow {MOTION["trace_slow"]} linear infinite;
      }}
      .arch-pdf-sweep {{
        transform-box: fill-box;
        transform-origin: center top;
        animation: archPdfSweep {MOTION["scan"]} {EASE_IN_OUT} infinite;
      }}
      .arch-lock-ring {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: archLockRing {MOTION["pulse"]} {EASE_IN_OUT} infinite;
      }}
      .arch-lock-brackets {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: archLockBrackets {MOTION["pulse"]} {EASE_IN_OUT} infinite;
      }}
      .arch-orbit-ring {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: archOrbit {MOTION["orbit"]} linear infinite;
      }}
      .arch-guard-sage {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: archArcPulse {MOTION["pulse"]} {EASE_IN_OUT} infinite;
      }}
      .arch-guard-verm {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: archArcPulse {MOTION["trace_mid"]} {EASE_IN_OUT} -3.2s infinite;
      }}
      .arch-live-dot {{
        animation: archSoftPulse {MOTION["pulse"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .arch-trace {
          stroke-dasharray: none !important;
          stroke-dashoffset: 0 !important;
          opacity: 0.85 !important;
        }
        .arch-pdf-sweep {
          transform: translateY(96px) !important;
          opacity: 0.45 !important;
        }
        .arch-lock-ring,
        .arch-lock-brackets,
        .arch-orbit-ring,
        .arch-guard-sage,
        .arch-guard-verm {
          opacity: 0.85 !important;
          transform: none !important;
        }
        .arch-live-dot {
          opacity: 1 !important;
        }
    """.strip()

    panels = (
        (
            "PDF-TRIAGE-PLUS",
            "DOC-01",
            "structural PDF object & evasion scan",
            _render_panel_pdf_triage(palette),
            "triangle",
            palette.signal_vermilion,
        ),
        (
            "AGENT HARNESSES",
            "STD-02",
            "portable agentskills.io YAML + MD",
            _render_panel_harnesses(palette),
            "square",
            palette.ink_primary,
        ),
        (
            "GUARDRAILS",
            "CTL-03",
            "prompt injection, verification & HITL",
            _render_panel_guardrails(palette),
            "circle",
            palette.signal_sage,
        ),
    )

    body_parts: list[str] = [
        plate_backdrop(spec, palette),
        registration_marks(spec, palette, inset=12),
    ]

    for idx, ((col_x, col_w), (title, code, sub, artwork, glyph, glyph_fill)) in enumerate(
        zip(cols, panels)
    ):
        clip_id = f"arch-clip-{idx}-{theme}"
        body_parts.append(f'  <g aria-label="{esc(title)} architectural panel">')
        body_parts.append(
            f'    <rect x="{col_x:.1f}" y="20" width="{col_w:.1f}" height="168" rx="0" '
            f'fill="{palette.bg_plate}" stroke="{palette.rule_subtle}" stroke-width="0.85" />'
        )
        body_parts.append(
            f'    <g transform="translate({col_x:.1f}, 20)" clip-path="url(#{clip_id})">\n'
            f"{artwork}\n"
            f"    </g>"
        )
        body_parts.append(
            f'    <rect x="{col_x:.1f}" y="20" width="{col_w:.1f}" height="168" rx="0" '
            f'fill="none" stroke="{palette.rule_subtle}" stroke-width="0.85" />'
        )
        body_parts.append(glyph_by_kind(glyph, col_x + 5.0, 206.0, 6.8, glyph_fill))
        body_parts.append(
            f'    <text x="{col_x + 15.0:.1f}" y="210" class="t-mono" font-size="11.5" '
            f'font-weight="700" letter-spacing="0.5" fill="{palette.ink_primary}">'
            f"{esc(title)}</text>"
        )
        body_parts.append(
            f'    <text x="{col_x + col_w:.1f}" y="210" text-anchor="end" class="t-mono" '
            f'font-size="9.5" letter-spacing="0.6" fill="{palette.ink_callout}">'
            f"{esc(code)}</text>"
        )
        body_parts.append(
            f'    <text x="{col_x:.1f}" y="227" class="t-mono" font-size="10" '
            f'fill="{palette.ink_muted}">{esc(sub)}</text>'
        )
        body_parts.append("  </g>")

    # Bottom Architectural Status Ruler
    body_parts.append('  <g aria-label="Architectural Status Ruler">')
    body_parts.append(
        f'    <line x1="24" y1="242" x2="816" y2="242" '
        f'stroke="{palette.rule_subtle}" stroke-width="0.8" />'
    )
    body_parts.append(
        f'    <circle class="arch-live-dot" cx="29" cy="259.5" r="2.3" '
        f'fill="{palette.signal_sage}" />'
    )
    body_parts.append(
        f'    <text x="39" y="263" class="t-mono" font-size="9.8" '
        f'letter-spacing="0.85" fill="{palette.ink_secondary}">'
        "STANDARD: AGENTSKILLS.IO · ACTIVE: PDF-TRIAGE-PLUS · OPEN SOURCE · MIT LICENSE</text>"
    )
    body_parts.append(
        f'    <text x="816" y="263" text-anchor="end" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.8" fill="{palette.ink_callout}">FIG. 02</text>'
    )
    body_parts.append("  </g>")

    return svg_document(
        spec=spec,
        title="CyberSec-Skills — Three-Panel Architecture Triptych",
        desc=(
            "Three architectural plates detailing PDF-TRIAGE-PLUS structural scanning, "
            "portable agentskills.io agent harness routing, and prompt-injection, "
            "verification, and human approval guardrails."
        ),
        style_css=style_css,
        defs_body=defs_body,
        body="\n".join(body_parts),
        reduced_motion_rules=reduced_motion_rules,
    )


# ---------------------------------------------------------------------------
# CLICKABLE HARDWARE-KEY NAV TILES (174 x 30, rx="0")
# ---------------------------------------------------------------------------


def render_nav_tile(tile: NavTileSpec, palette: ThemePalette) -> str:
    spec = CanvasSpec(width=174, height=30)
    accent = resolve_accent(palette, tile.accent)

    body = "\n".join(
        [
            f'  <rect x="0" y="0" width="{spec.width}" height="{spec.height}" rx="0" '
            f'fill="{palette.bg_canvas}" />',
            f'  <rect x="0.5" y="0.5" width="{spec.width - 1}" height="{spec.height - 1}" rx="0" '
            f'fill="none" stroke="{palette.rule_subtle}" stroke-width="0.85" />',
            '  <g aria-hidden="true">',
            f'    <rect x="0" y="0" width="2" height="7" rx="0" fill="{accent}" />',
            f'    <rect x="0" y="0" width="7" height="2" rx="0" fill="{accent}" />',
            glyph_by_kind(tile.glyph, 14.0, 15.0, 5.5, accent),
            "  </g>",
            f'  <text x="26" y="18.5" class="t-mono" font-size="10" '
            f'font-weight="600" letter-spacing="0.3" fill="{palette.ink_primary}">'
            f"{esc(tile.label)}</text>",
            f'  <text x="162" y="18.5" text-anchor="end" class="t-mono" '
            f'font-size="10" fill="{palette.ink_muted}" aria-hidden="true">'
            f"{esc(tile.arrow)}</text>",
        ]
    )

    return svg_document(
        spec=spec,
        title=f"CyberSec-Skills — {tile.label}",
        desc=tile.desc,
        style_css="",
        defs_body="",
        body=body,
        reduced_motion_rules="",
    )


# ---------------------------------------------------------------------------
# FOOTER PLATE (840 x 56, rx="0")
# ---------------------------------------------------------------------------


def render_footer(palette: ThemePalette) -> str:
    spec = CanvasSpec(width=840, height=56)

    style_css = f"""
      @keyframes benihime-monogram-pulse {{
        0%, 100% {{ opacity: 0.72; }}
        50% {{ opacity: 1; }}
      }}
      .benihime-monogram {{
        animation: benihime-monogram-pulse {MOTION["pulse"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .benihime-monogram {
          opacity: 1 !important;
        }
    """.strip()

    colophon = (
        "NLX64 RESEARCH LAB\u00a0\u00a0·\u00a0\u00a0"
        "DEFENSIVE AI AGENT SKILLS\u00a0\u00a0·\u00a0\u00a0MIT"
    )
    diamond_points = "406.5,13.2 410.3,17.0 406.5,20.8 402.7,17.0"

    body = "\n".join(
        [
            plate_backdrop(spec, palette),
            registration_marks(spec, palette, inset=10, radius=2.0, arm=4.0),
            '  <g aria-hidden="true">',
            f'    <line x1="48" y1="17" x2="390" y2="17" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.7" />',
            f'    <line x1="450" y1="17" x2="792" y2="17" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.7" />',
            f'    <line x1="48" y1="14.5" x2="48" y2="19.5" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />',
            f'    <line x1="792" y1="14.5" x2="792" y2="19.5" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />',
            "  </g>",
            '  <g class="benihime-monogram" aria-label="Benihime Monogram">',
            f'    <polygon points="{diamond_points}" fill="none" '
            f'stroke="{palette.signal_vermilion}" stroke-width="0.95" />',
            f'    <circle cx="406.5" cy="17.0" r="1.2" fill="{palette.signal_vermilion}" />',
            f'    <text x="415.5" y="20.4" class="t-mono" font-size="10" '
            f'letter-spacing="1.0" fill="{palette.signal_vermilion}">紅姫</text>',
            "  </g>",
            f'  <text x="420" y="40" text-anchor="middle" class="t-mono" '
            f'font-size="10" letter-spacing="1.35" '
            f'fill="{palette.ink_muted}">{esc(colophon)}</text>',
        ]
    )

    return svg_document(
        spec=spec,
        title="NLx64 CyberSec-Skills — Verified Plate Footer",
        desc="Benihime vermilion monogram divider and architectural colophon for NLx64 CyberSec-Skills.",
        style_css=style_css,
        defs_body="",
        body=body,
        reduced_motion_rules=reduced_motion_rules,
    )


def build_all() -> list[Path]:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    for theme_name, palette in PALETTES.items():
        outputs: dict[str, str] = {
            f"hero-{theme_name}.svg": render_hero(palette),
            f"architecture-{theme_name}.svg": render_architecture(palette),
            f"footer-{theme_name}.svg": render_footer(palette),
        }
        for tile in NAV_TILES:
            outputs[f"{tile.slug}-{theme_name}.svg"] = render_nav_tile(tile, palette)

        for filename, svg_content in outputs.items():
            out_path = ASSETS_DIR / filename
            out_path.write_text(svg_content, encoding="utf-8")
            written.append(out_path)

    return written


def main() -> int:
    written = build_all()
    total_bytes = sum(p.stat().st_size for p in written)
    print(f"Generated {len(written)} SVG assets in {ASSETS_DIR} ({total_bytes:,} bytes total):")
    for path in sorted(written):
        print(f"  - {path.relative_to(REPO_ROOT).as_posix()} ({path.stat().st_size:,} B)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
