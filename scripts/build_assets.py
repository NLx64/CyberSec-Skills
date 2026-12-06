#!/usr/bin/env python3
"""Deterministic stdlib-only SVG asset generator for NLx64/CyberSec-Skills.

Implements the Hacktron.ai x NLx64 Architectural Drafting design system with
100% bespoke plates engineered specifically for CyberSec-Skills & pdf-triage-plus:
  - hero-{dark,light}.svg       (840x384): Exploded 5-Layer Isometric X-Ray PDF Dissection
  - about-skill-{dark,light}.svg(840x340): Live 5-Stage Dissection Ribbon + Swiss Spec Sheet
  - sec-*-{dark,light}.svg      (840x34) : Slim Architectural Section Header Bars
  - footer-{dark,light}.svg     (840x56) : Original Protocol Shield/Bracket Monogram [◈]
  - nav-*-{dark,light}.svg      (174x30) : Clickable Hardware-Key Navigation Tiles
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
    "cycle": "9.0s",
    "pulse": "6.5s",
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


@dataclass(frozen=True)
class SectionBarSpec:
    slug: str
    code: str
    title: str
    meta: str
    glyph: str
    accent: str
    desc: str


SECTION_BARS: tuple[SectionBarSpec, ...] = (
    SectionBarSpec(
        slug="sec-about",
        code="SEC-01",
        title="ABOUT & METHODOLOGY",
        meta="0/63 VT → 95/100 STRUCTURAL",
        glyph="triangle",
        accent="vermilion",
        desc="Section 01 architectural header bar: About and structural PDF triage methodology.",
    ),
    SectionBarSpec(
        slug="sec-skills",
        code="SEC-02",
        title="AVAILABLE SKILLS",
        meta="AGENTSKILLS.IO CATALOG",
        glyph="square",
        accent="sage",
        desc="Section 02 architectural header bar: Available defensive AI agent skills catalog.",
    ),
    SectionBarSpec(
        slug="sec-quickstart",
        code="SEC-03",
        title="QUICK START",
        meta="CLAUDE CODE · CODEX",
        glyph="circle",
        accent="slate",
        desc="Section 03 architectural header bar: Quick start setup for Claude Code and Codex.",
    ),
    SectionBarSpec(
        slug="sec-guardrails",
        code="SEC-04",
        title="SECURITY GUARDRAILS",
        meta="ISOLATION · VERIFICATION · HITL",
        glyph="triangle",
        accent="vermilion",
        desc="Section 04 architectural header bar: Core security guardrails for defensive AI agents.",
    ),
)


def esc(text: str) -> str:
    return escape(text, quote=True)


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


# ---------------------------------------------------------------------------
# ISOMETRIC GEOMETRY HELPERS (HERO EXPLODED PDF DISSECTION)
# ---------------------------------------------------------------------------

# Architectural 3/4 isometric half-axes for a document sheet lying in 3D space:
# +u runs right-down along text reading direction; +v runs left-down along page depth.
ISO_HU = (66.0, 22.0)
ISO_HV = (-56.0, 21.0)


def iso_pt(
    cx: float,
    cy: float,
    u: float,
    v: float,
    scale: float = 1.0,
) -> tuple[float, float]:
    x = cx + (u * ISO_HU[0] + v * ISO_HV[0]) * scale
    y = cy + (u * ISO_HU[1] + v * ISO_HV[1]) * scale
    return (round(x, 2), round(y, 2))


def iso_poly_str(
    cx: float,
    cy: float,
    coords: tuple[tuple[float, float], ...],
    scale: float = 1.0,
) -> str:
    pts = [iso_pt(cx, cy, u, v, scale=scale) for u, v in coords]
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def iso_line(
    cx: float,
    cy: float,
    u1: float,
    v1: float,
    u2: float,
    v2: float,
    stroke: str,
    width: float = 0.85,
    extra: str = "",
) -> str:
    x1, y1 = iso_pt(cx, cy, u1, v1)
    x2, y2 = iso_pt(cx, cy, u2, v2)
    extra_str = f" {extra}" if extra else ""
    return (
        f'      <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{stroke}" stroke-width="{width}"{extra_str} />'
    )


def iso_slab_edges(
    cx: float,
    cy: float,
    thickness: float,
    fill_left: str,
    fill_right: str,
    stroke: str,
    stroke_width: float = 0.75,
) -> str:
    """Render thin isometric slab thickness along the two front-facing edges (P3->P2->P1)."""
    p1 = iso_pt(cx, cy, 1.0, -1.0)
    p2 = iso_pt(cx, cy, 1.0, 1.0)
    p3 = iso_pt(cx, cy, -1.0, 1.0)
    left_face = (
        f"{p3[0]:.1f},{p3[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} "
        f"{p2[0]:.1f},{p2[1] + thickness:.1f} {p3[0]:.1f},{p3[1] + thickness:.1f}"
    )
    right_face = (
        f"{p2[0]:.1f},{p2[1]:.1f} {p1[0]:.1f},{p1[1]:.1f} "
        f"{p1[0]:.1f},{p1[1] + thickness:.1f} {p2[0]:.1f},{p2[1] + thickness:.1f}"
    )
    return "\n".join(
        [
            f'      <polygon points="{left_face}" fill="{fill_left}" '
            f'stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="miter" />',
            f'      <polygon points="{right_face}" fill="{fill_right}" '
            f'stroke="{stroke}" stroke-width="{stroke_width}" stroke-linejoin="miter" />',
        ]
    )


# ---------------------------------------------------------------------------
# PLATE 1: HERO (840 x 384, rx="0")
# EXPLODED 5-LAYER ISOMETRIC X-RAY DISSECTION OF AN INFECTED PDF
# ---------------------------------------------------------------------------


def render_hero(palette: ThemePalette) -> str:
    spec = CanvasSpec(width=840, height=384)
    theme = palette.name
    is_dark = theme == "dark"

    stack_cx = 238.0
    cy_l1 = 96.0
    cy_l2 = 133.0
    cy_l3 = 170.0
    cy_l4 = 207.0
    cy_l5 = 244.0

    # Base sheet corners in (u, v) space
    full_sheet = ((-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0))
    # Top cover sheet with subtle document folded-corner bevel near top-right (u=1, v=-1)
    cover_sheet = ((-1.0, -1.0), (0.74, -1.0), (1.0, -0.72), (1.0, 1.0), (-1.0, 1.0))
    cover_fold = ((0.74, -1.0), (0.74, -0.72), (1.0, -0.72))

    # Theme-tuned translucency for architectural glass-blueprint plates
    plate_fill_op = "0.82" if is_dark else "0.84"
    l3_fill_op = "0.70" if is_dark else "0.74"
    grid_op = "0.38" if is_dark else "0.52"
    vermilion_wash_op = "0.16" if is_dark else "0.12"
    xray_wash_op = "0.08" if is_dark else "0.07"

    defs_body = f"""    <pattern id="hero-grid-{theme}" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{palette.rule_faint}" stroke-width="0.65" />
    </pattern>
    <pattern id="iso-hatch-{theme}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(22)">
      <line x1="0" y1="0" x2="0" y2="7" stroke="{palette.hatch_light}" stroke-width="0.65" stroke-opacity="0.45" />
    </pattern>
    <pattern id="iso-danger-hatch-{theme}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-24)">
      <line x1="0" y1="0" x2="0" y2="6" stroke="{palette.signal_vermilion}" stroke-width="0.7" stroke-opacity="0.42" />
    </pattern>
    <clipPath id="hero-blueprint-clip-{theme}">
      <rect x="24" y="43" width="792" height="264" />
    </clipPath>
    <clipPath id="hero-callout-clip-0-{theme}">
      <rect class="co-wipe co-wipe-0" x="492" y="64" width="320" height="40" />
    </clipPath>
    <clipPath id="hero-callout-clip-1-{theme}">
      <rect class="co-wipe co-wipe-1" x="492" y="110" width="320" height="40" />
    </clipPath>
    <clipPath id="hero-callout-clip-2-{theme}">
      <rect class="co-wipe co-wipe-2" x="492" y="156" width="320" height="40" />
    </clipPath>
    <clipPath id="hero-callout-clip-3-{theme}">
      <rect class="co-wipe co-wipe-3" x="492" y="200" width="320" height="40" />
    </clipPath>"""

    style_css = f"""
      @keyframes hero-l1-explode {{
        0%, 92%, 100% {{ transform: translateY(5px); }}
        28%, 38% {{ transform: translateY(-5px); }}
        62% {{ transform: translateY(1px); }}
      }}
      @keyframes hero-l2-explode {{
        0%, 92%, 100% {{ transform: translateY(2.5px); }}
        28%, 38% {{ transform: translateY(-2.5px); }}
        62% {{ transform: translateY(0.5px); }}
      }}
      @keyframes hero-l3-decompress {{
        0%, 92%, 100% {{ transform: translate(0px, 0px); }}
        24%, 44% {{ transform: translate(12px, 3px); }}
        68% {{ transform: translate(4px, 1px); }}
      }}
      @keyframes hero-l5-explode {{
        0%, 92%, 100% {{ transform: translateY(-4px); }}
        28%, 38% {{ transform: translateY(6px); }}
        62% {{ transform: translateY(3px); }}
      }}
      @keyframes hero-xray-sweep {{
        0% {{ transform: translateY(-111px); opacity: 0.72; }}
        11% {{ transform: translateY(-74px); opacity: 0.80; }}
        21% {{ transform: translateY(-37px); opacity: 0.88; }}
        30% {{ transform: translateY(0px); opacity: 1; }}
        38% {{ transform: translateY(0px); opacity: 1; }}
        54% {{ transform: translateY(37px); opacity: 0.90; }}
        68% {{ transform: translateY(37px); opacity: 0.78; }}
        88%, 100% {{ transform: translateY(-111px); opacity: 0.72; }}
      }}
      @keyframes hero-payload-flare {{
        0%, 22%, 52%, 100% {{ opacity: 0.62; }}
        30%, 38% {{ opacity: 1; }}
        44% {{ opacity: 0.82; }}
      }}
      @keyframes hero-reticle-lock {{
        0%, 22%, 52%, 100% {{ transform: scale(1.14); opacity: 0.35; }}
        30%, 38% {{ transform: scale(1.0); opacity: 1; }}
        44% {{ transform: scale(1.04); opacity: 0.72; }}
      }}
      @keyframes hero-ioc-flow {{
        0% {{ stroke-dashoffset: 168; opacity: 0.35; }}
        46% {{ stroke-dashoffset: 168; opacity: 0.45; }}
        66% {{ stroke-dashoffset: 0; opacity: 1; }}
        84% {{ stroke-dashoffset: -120; opacity: 0.5; }}
        100% {{ stroke-dashoffset: -168; opacity: 0.35; }}
      }}
      @keyframes hero-verdict-pulse {{
        0%, 44%, 86%, 100% {{ opacity: 0.78; }}
        56%, 72% {{ opacity: 1; }}
      }}
      @keyframes hero-vernier-draw {{
        0%, 26% {{ transform: scaleX(0.32); }}
        36% {{ transform: scaleX(0.88); }}
        52%, 78% {{ transform: scaleX(1.0); }}
        92%, 100% {{ transform: scaleX(0.32); }}
      }}
      @keyframes hero-dot-p1 {{
        0%, 14% {{ opacity: 1; }}
        22%, 100% {{ opacity: 0.45; }}
      }}
      @keyframes hero-dot-p2 {{
        0%, 14%, 32%, 100% {{ opacity: 0.45; }}
        20%, 27% {{ opacity: 1; }}
      }}
      @keyframes hero-dot-p3 {{
        0%, 25%, 48%, 100% {{ opacity: 0.55; }}
        30%, 40% {{ opacity: 1; }}
      }}
      @keyframes hero-dot-p4 {{
        0%, 46%, 78%, 100% {{ opacity: 0.45; }}
        54%, 68% {{ opacity: 1; }}
      }}
      @keyframes co-wipe-in {{
        0% {{ transform: scaleX(0); }}
        100% {{ transform: scaleX(1); }}
      }}
      @keyframes co-cursor-sweep {{
        0% {{ transform: translateX(0px); opacity: 0; }}
        8% {{ opacity: 1; }}
        88% {{ transform: translateX(226px); opacity: 0.95; }}
        100% {{ transform: translateX(234px); opacity: 0; }}
      }}
      .hero-l1 {{
        transform-box: fill-box;
        transform-origin: center;
        animation: hero-l1-explode {MOTION["cycle"]} {EASE_IN_OUT} infinite;
      }}
      .hero-l2 {{
        transform-box: fill-box;
        transform-origin: center;
        animation: hero-l2-explode {MOTION["cycle"]} {EASE_IN_OUT} infinite;
      }}
      .hero-l3 {{
        transform-box: fill-box;
        transform-origin: center;
        animation: hero-l3-decompress {MOTION["cycle"]} {EASE_IN_OUT} infinite;
      }}
      .hero-l5 {{
        transform-box: fill-box;
        transform-origin: center;
        animation: hero-l5-explode {MOTION["cycle"]} {EASE_IN_OUT} infinite;
      }}
      .hero-xray {{
        transform-box: fill-box;
        transform-origin: center;
        animation: hero-xray-sweep {MOTION["cycle"]} {EASE_IN_OUT} infinite;
      }}
      .hero-payload-flare {{
        animation: hero-payload-flare {MOTION["cycle"]} {EASE_IN_OUT} infinite;
      }}
      .hero-reticle {{
        transform-box: fill-box;
        transform-origin: center;
        animation: hero-reticle-lock {MOTION["cycle"]} {EASE_OUT} infinite;
      }}
      .hero-ioc-pulse {{
        stroke-dasharray: 26 142;
        animation: hero-ioc-flow {MOTION["cycle"]} linear infinite;
      }}
      .hero-verdict-score {{
        animation: hero-verdict-pulse {MOTION["cycle"]} {EASE_IN_OUT} infinite;
      }}
      .hero-vernier-bar {{
        transform-box: fill-box;
        transform-origin: left center;
        animation: hero-vernier-draw {MOTION["cycle"]} {EASE_OUT} infinite;
      }}
      .hero-dot-p1 {{ animation: hero-dot-p1 {MOTION["cycle"]} linear infinite; }}
      .hero-dot-p2 {{ animation: hero-dot-p2 {MOTION["cycle"]} linear infinite; }}
      .hero-dot-p3 {{ animation: hero-dot-p3 {MOTION["cycle"]} linear infinite; }}
      .hero-dot-p4 {{ animation: hero-dot-p4 {MOTION["cycle"]} linear infinite; }}
      .co-wipe {{
        transform-box: fill-box;
        transform-origin: left center;
        animation: co-wipe-in {MOTION["reveal"]} {EASE_OUT} both;
      }}
      .co-wipe-0 {{ animation-delay: 0.08s; }}
      .co-wipe-1 {{ animation-delay: 0.22s; }}
      .co-wipe-2 {{ animation-delay: 0.36s; }}
      .co-wipe-3 {{ animation-delay: 0.50s; }}
      .co-cursor {{
        transform-box: fill-box;
        transform-origin: left center;
        animation: co-cursor-sweep {MOTION["reveal"]} {EASE_OUT} both;
      }}
      .co-cursor-0 {{ animation-delay: 0.08s; }}
      .co-cursor-1 {{ animation-delay: 0.22s; }}
      .co-cursor-2 {{ animation-delay: 0.36s; }}
      .co-cursor-3 {{ animation-delay: 0.50s; }}
    """.strip()

    reduced_motion_rules = """
        .hero-l1, .hero-l2, .hero-l3, .hero-l5, .hero-xray, .hero-reticle, .hero-vernier-bar, .co-wipe {
          transform: none !important;
          opacity: 1 !important;
        }
        .hero-payload-flare, .hero-verdict-score, .hero-dot-p1, .hero-dot-p2, .hero-dot-p3, .hero-dot-p4 {
          opacity: 1 !important;
        }
        .hero-ioc-pulse {
          stroke-dasharray: none !important;
          stroke-dashoffset: 0 !important;
          opacity: 0.8 !important;
        }
        .co-cursor {
          opacity: 0 !important;
        }
    """.strip()

    body: list[str] = [
        plate_backdrop(spec, palette),
        registration_marks(spec, palette, inset=12),
    ]

    # --- TOP ARCHITECTURAL HEADER STRIP (y=0..42) ---
    body.append('  <g aria-label="Plate Header">')
    body.append(
        f'    <text x="28" y="28" class="t-mono" font-size="9.5" letter-spacing="0.85" '
        f'fill="{palette.ink_callout}">FIG. 01 · STRUCTURAL PDF TRIAGE</text>'
    )
    body.append(
        f'    <text x="420" y="29" text-anchor="middle" class="t-display" font-size="13.5" '
        f'font-weight="700" letter-spacing="3.0" fill="{palette.ink_primary}">'
        "CYBERSEC-SKILLS</text>"
    )
    # Sharp unrounded metadata stamps [AGENTSKILLS] [MIT]
    body.append(
        f'    <rect x="668" y="15" width="94" height="17" rx="0" fill="none" '
        f'stroke="{palette.rule_strong}" stroke-width="0.75" />'
    )
    body.append(
        f'    <text x="715" y="26.8" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.55" fill="{palette.ink_secondary}">AGENTSKILLS</text>'
    )
    body.append(
        f'    <rect x="768" y="15" width="44" height="17" rx="0" fill="none" '
        f'stroke="{palette.rule_strong}" stroke-width="0.75" />'
    )
    body.append(
        f'    <text x="790" y="26.8" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.6" fill="{palette.ink_secondary}">MIT</text>'
    )
    body.append(
        f'    <line x1="24" y1="42" x2="816" y2="42" stroke="{palette.rule_subtle}" stroke-width="0.8" />'
    )
    body.append("  </g>")

    # --- SUBTLE BLUEPRINT GRID BACKDROP (clipped to drawing bay) ---
    body.append(
        f'  <g clip-path="url(#hero-blueprint-clip-{theme})" aria-hidden="true">'
    )
    body.append(
        f'    <rect x="24" y="43" width="792" height="264" fill="url(#hero-grid-{theme})" '
        f'opacity="{grid_op}" />'
    )
    # Subtle axis datum ticks along upper blueprint rail
    tick_lines = []
    for tx in range(48, 800, 48):
        tick_lines.append(f"M {tx} 42 L {tx} 46.5")
    body.append(
        f'    <path d="{" ".join(tick_lines)}" stroke="{palette.rule_strong}" '
        f'stroke-width="0.65" opacity="0.65" />'
    )
    body.append("  </g>")

    # --- LEFT-CENTER: EXPLODED 5-LAYER ISOMETRIC WIREFRAME PDF ---
    body.append('  <g aria-label="Exploded 5-Layer Isometric Wireframe PDF Dissection">')

    # Specimen label top-left & vertical Z-axis elevation scale
    body.append(
        f'    <text x="28" y="61" class="t-mono" font-size="9.5" letter-spacing="0.45" '
        f'fill="{palette.ink_callout}">FILE // invoice_2026.pdf</text>'
    )
    # Vertical Z-axis elevation rail on left side of stack
    body.append(
        f'    <line x1="104" y1="84" x2="104" y2="256" stroke="{palette.rule_subtle}" stroke-width="0.8" />'
    )
    z_labels = (
        (cy_l1, "L1 COVER", palette.ink_secondary, "400"),
        (cy_l2, "L2 /Catalog", palette.ink_secondary, "400"),
        (cy_l3, "L3 /ObjStm", palette.ink_secondary, "400"),
        (cy_l4, "L4 /JS", palette.signal_vermilion, "700"),
        (cy_l5, "L5 IOCs", palette.ink_secondary, "400"),
    )
    for ly, lbl, col, fw in z_labels:
        tick_col = palette.signal_vermilion if lbl == "L4 /JS" else palette.rule_strong
        body.append(
            f'    <line x1="100" y1="{ly:.1f}" x2="108" y2="{ly:.1f}" '
            f'stroke="{tick_col}" stroke-width="0.9" />'
        )
        body.append(
            f'    <text x="95" y="{ly + 3.4:.1f}" text-anchor="end" class="t-mono" '
            f'font-size="9.5" font-weight="{fw}" fill="{col}">{esc(lbl)}</text>'
        )

    # Vertical isometric corner alignment plumb-lines (da Vinci exploded guide axes)
    body.append('    <g aria-hidden="true">')
    for u_c, v_c in full_sheet:
        top_x, top_y = iso_pt(stack_cx, cy_l1, u_c, v_c)
        bot_x, bot_y = iso_pt(stack_cx, cy_l5, u_c, v_c)
        body.append(
            f'      <line x1="{top_x:.1f}" y1="{top_y:.1f}" x2="{bot_x:.1f}" y2="{bot_y:.1f}" '
            f'stroke="{palette.rule_strong}" stroke-width="0.65" stroke-dasharray="2.5 3.5" '
            f'opacity="0.65" />'
        )
    body.append("    </g>")

    # ---- LAYER 5 (BOTTOM): IOC / VERDICT EXTRACT ----
    body.append('    <g class="hero-l5" aria-label="Layer 5: IOC and Verdict Extraction Plate">')
    body.append(
        iso_slab_edges(
            stack_cx, cy_l5, 3.0, palette.bg_canvas, palette.rule_faint, palette.line_secondary, 0.7
        )
    )
    body.append(
        f'      <polygon points="{iso_poly_str(stack_cx, cy_l5, full_sheet)}" '
        f'fill="{palette.bg_plate}" fill-opacity="{plate_fill_op}" '
        f'stroke="{palette.line_secondary}" stroke-width="0.95" stroke-linejoin="miter" />'
    )
    # Isometric extraction grid + 3 vermilion IOC indicator diamonds converging to front-right
    body.append(iso_line(stack_cx, cy_l5, -0.75, -0.35, 0.75, -0.35, palette.rule_subtle, 0.65))
    body.append(iso_line(stack_cx, cy_l5, -0.75, 0.15, 0.75, 0.15, palette.rule_subtle, 0.65))
    body.append(iso_line(stack_cx, cy_l5, -0.75, 0.62, 0.75, 0.62, palette.rule_subtle, 0.65))
    for ioc_u, ioc_v in ((-0.42, -0.35), (-0.12, 0.15), (-0.38, 0.62)):
        ix, iy = iso_pt(stack_cx, cy_l5, ioc_u, ioc_v)
        ex, ey = iso_pt(stack_cx, cy_l5, 0.92, ioc_v)
        body.append(
            f'      <line x1="{ix:.1f}" y1="{iy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
            f'stroke="{palette.signal_vermilion}" stroke-width="0.9" stroke-opacity="0.75" />'
        )
        body.append(
            f'      <polygon points="{ix:.1f},{iy - 3.2:.1f} {ix + 3.2:.1f},{iy:.1f} '
            f'{ix:.1f},{iy + 3.2:.1f} {ix - 3.2:.1f},{iy:.1f}" fill="{palette.signal_vermilion}" />'
        )
    # Corner accent ticks on L5
    body.append(iso_line(stack_cx, cy_l5, 0.78, 0.92, 0.94, 0.92, palette.signal_vermilion, 1.1))
    body.append(iso_line(stack_cx, cy_l5, 0.94, 0.72, 0.94, 0.92, palette.signal_vermilion, 1.1))
    body.append("    </g>")

    # ---- LAYER 4 (HERO): INFECTED /JS PAYLOAD ----
    body.append('    <g aria-label="Layer 4: Infected Obfuscated JavaScript Payload">')
    body.append(
        iso_slab_edges(
            stack_cx,
            cy_l4,
            3.5,
            palette.signal_vermilion_soft,
            palette.bg_canvas,
            palette.signal_vermilion,
            0.9,
        )
    )
    body.append(
        f'      <polygon points="{iso_poly_str(stack_cx, cy_l4, full_sheet)}" '
        f'fill="{palette.bg_plate}" fill-opacity="0.90" stroke="none" />'
    )
    body.append(
        f'      <polygon class="hero-payload-flare" points="{iso_poly_str(stack_cx, cy_l4, full_sheet)}" '
        f'fill="{palette.signal_vermilion}" fill-opacity="{vermilion_wash_op}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.45" stroke-linejoin="miter" />'
    )
    # Danger-hatched payload band across the center of Layer 4
    danger_band = ((-0.88, -0.58), (0.88, -0.58), (0.88, 0.62), (-0.88, 0.62))
    body.append(
        f'      <polygon points="{iso_poly_str(stack_cx, cy_l4, danger_band)}" '
        f'fill="url(#iso-danger-hatch-{theme})" stroke="{palette.signal_vermilion}" '
        f'stroke-width="0.65" stroke-opacity="0.55" />'
    )
    # Jagged obfuscated JS / evasion waveform & hex payload bars inside Layer 4
    jagged_pts = (
        (-0.74, -0.25),
        (-0.48, -0.40),
        (-0.26, -0.10),
        (-0.02, -0.44),
        (0.22, -0.06),
        (0.46, -0.36),
        (0.72, -0.16),
    )
    jagged_str = " ".join(
        f"{iso_pt(stack_cx, cy_l4, u, v)[0]:.1f},{iso_pt(stack_cx, cy_l4, u, v)[1]:.1f}"
        for u, v in jagged_pts
    )
    body.append(
        f'      <polyline class="hero-payload-flare" points="{jagged_str}" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.35" />'
    )
    # Obfuscated hex code blocks + evasion hook lines
    body.append(iso_line(stack_cx, cy_l4, -0.74, 0.14, -0.18, 0.14, palette.signal_vermilion, 1.15))
    body.append(iso_line(stack_cx, cy_l4, -0.04, 0.14, 0.68, 0.14, palette.ink_primary, 0.95))
    body.append(iso_line(stack_cx, cy_l4, -0.74, 0.38, 0.18, 0.38, palette.signal_vermilion, 1.15))
    body.append(iso_line(stack_cx, cy_l4, 0.32, 0.38, 0.72, 0.38, palette.signal_vermilion, 1.0))
    body.append(iso_line(stack_cx, cy_l4, -0.58, 0.76, 0.42, 0.76, palette.line_secondary, 0.75))
    body.append("    </g>")

    # ---- LAYER 3: /ObjStm COMPRESSED STREAM (slides out right as it decompresses!) ----
    # Static base sits slightly pulled out (+4, +1.5) so even static/reduced-motion shows decompression!
    l3_cx, l3_cy = stack_cx + 4.0, cy_l3 + 1.5
    body.append('    <g class="hero-l3" aria-label="Layer 3: Decompressing FlateDecode Object Stream">')
    body.append(
        iso_slab_edges(
            l3_cx, l3_cy, 2.8, palette.bg_canvas, palette.rule_faint, palette.line_secondary, 0.75
        )
    )
    body.append(
        f'      <polygon points="{iso_poly_str(l3_cx, l3_cy, full_sheet)}" '
        f'fill="{palette.bg_plate}" fill-opacity="{l3_fill_op}" '
        f'stroke="{palette.line_primary}" stroke-width="0.95" stroke-linejoin="miter" />'
    )
    body.append(
        f'      <polygon points="{iso_poly_str(l3_cx, l3_cy, full_sheet)}" '
        f'fill="url(#iso-hatch-{theme})" stroke="none" />'
    )
    # Folded compression crease & nested inner object packet wireframe
    nested_pkt = ((-0.62, -0.52), (0.66, -0.52), (0.66, 0.56), (-0.62, 0.56))
    body.append(
        f'      <polygon points="{iso_poly_str(l3_cx, l3_cy, nested_pkt)}" '
        f'fill="{palette.bg_canvas}" fill-opacity="0.48" '
        f'stroke="{palette.line_secondary}" stroke-width="0.85" stroke-dasharray="3.5 2.5" />'
    )
    body.append(iso_line(l3_cx, l3_cy, -0.62, 0.02, 0.66, 0.02, palette.line_secondary, 0.75))
    body.append(iso_line(l3_cx, l3_cy, 0.02, -0.52, 0.02, 0.56, palette.line_secondary, 0.75))
    # Tiny decompression pull-out vector arrow on front-right edge
    ax1, ay1 = iso_pt(l3_cx, l3_cy, 1.0, 0.0)
    body.append(
        f'      <path d="M {ax1 + 3:.1f} {ay1:.1f} L {ax1 + 11:.1f} {ay1 + 2.5:.1f} '
        f'M {ax1 + 8:.1f} {ay1 - 0.8:.1f} L {ax1 + 11:.1f} {ay1 + 2.5:.1f} L {ax1 + 7:.1f} {ay1 + 4.3:.1f}" '
        f'fill="none" stroke="{palette.ink_callout}" stroke-width="0.85" />'
    )
    body.append("    </g>")

    # ---- IMPACT-FRAME RETICLE LOCK (foreground X-ray HUD locked cleanly on Layer 4 payload core) ----
    rx_c, ry_c = iso_pt(stack_cx, cy_l4, 0.04, 0.24)
    body.append('    <g class="hero-reticle" aria-hidden="true">')
    b_w, b_h, arm = 25.0, 14.5, 6.8
    brackets = (
        f"M {rx_c - b_w:.1f} {ry_c - b_h + arm:.1f} L {rx_c - b_w:.1f} {ry_c - b_h:.1f} L {rx_c - b_w + arm:.1f} {ry_c - b_h:.1f} "
        f"M {rx_c + b_w - arm:.1f} {ry_c - b_h:.1f} L {rx_c + b_w:.1f} {ry_c - b_h:.1f} L {rx_c + b_w:.1f} {ry_c - b_h + arm:.1f} "
        f"M {rx_c - b_w:.1f} {ry_c + b_h - arm:.1f} L {rx_c - b_w:.1f} {ry_c + b_h:.1f} L {rx_c - b_w + arm:.1f} {ry_c + b_h:.1f} "
        f"M {rx_c + b_w - arm:.1f} {ry_c + b_h:.1f} L {rx_c + b_w:.1f} {ry_c + b_h:.1f} L {rx_c + b_w:.1f} {ry_c + b_h - arm:.1f}"
    )
    body.append(
        f'      <path d="{brackets}" fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.4" />'
    )
    body.append(
        f'      <circle cx="{rx_c:.1f}" cy="{ry_c:.1f}" r="5.8" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.0" />'
    )
    body.append(
        f'      <circle cx="{rx_c:.1f}" cy="{ry_c:.1f}" r="2.0" fill="{palette.signal_vermilion}" />'
    )
    body.append("    </g>")

    # ---- VERTICAL /OpenAction TRIGGER WIRE (piercing from Layer 2 straight down into Layer 4!) ----
    trig_top = iso_pt(stack_cx, cy_l2, -0.18, 0.22)
    trig_bot = iso_pt(stack_cx, cy_l4, -0.18, 0.22)
    body.append('    <g aria-hidden="true">')
    body.append(
        f'      <line x1="{trig_top[0]:.1f}" y1="{trig_top[1]:.1f}" '
        f'x2="{trig_bot[0]:.1f}" y2="{trig_bot[1]:.1f}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.0" stroke-dasharray="2.5 2" />'
    )
    body.append(
        f'      <circle cx="{trig_bot[0]:.1f}" cy="{trig_bot[1]:.1f}" r="2.2" '
        f'fill="{palette.signal_vermilion}" />'
    )
    body.append("    </g>")

    # ---- LAYER 2: %PDF-1.7 /Catalog & /OpenAction ----
    body.append('    <g class="hero-l2" aria-label="Layer 2: PDF Catalog and OpenAction Object Map">')
    body.append(
        iso_slab_edges(
            stack_cx, cy_l2, 2.6, palette.bg_canvas, palette.rule_faint, palette.line_secondary, 0.7
        )
    )
    body.append(
        f'      <polygon points="{iso_poly_str(stack_cx, cy_l2, full_sheet)}" '
        f'fill="{palette.bg_plate}" fill-opacity="{plate_fill_op}" '
        f'stroke="{palette.line_primary}" stroke-width="0.95" stroke-linejoin="miter" />'
    )
    # Structural object reference tree inside Layer 2
    nodes_l2 = (
        (-0.55, -0.45, palette.line_primary),
        (0.25, -0.45, palette.line_secondary),
        (-0.18, 0.22, palette.signal_vermilion),  # /OpenAction trigger node!
        (0.55, 0.35, palette.line_secondary),
    )
    # Tree rails
    body.append(iso_line(stack_cx, cy_l2, -0.55, -0.45, 0.25, -0.45, palette.line_secondary, 0.85))
    body.append(iso_line(stack_cx, cy_l2, -0.55, -0.45, -0.55, 0.22, palette.line_secondary, 0.85))
    body.append(iso_line(stack_cx, cy_l2, -0.55, 0.22, -0.18, 0.22, palette.signal_vermilion, 1.0))
    body.append(iso_line(stack_cx, cy_l2, 0.25, -0.45, 0.25, 0.35, palette.line_secondary, 0.85))
    body.append(iso_line(stack_cx, cy_l2, 0.25, 0.35, 0.55, 0.35, palette.line_secondary, 0.85))
    for nu, nv, ncol in nodes_l2:
        nx, ny = iso_pt(stack_cx, cy_l2, nu, nv)
        body.append(
            f'      <rect x="{nx - 2.6:.1f}" y="{ny - 2.6:.1f}" width="5.2" height="5.2" rx="0" '
            f'fill="{palette.bg_canvas}" stroke="{ncol}" stroke-width="1.0" />'
        )
    body.append("    </g>")

    # ---- LAYER 1 (TOP): DECOY COVER SHEET (VT 0/63) ----
    body.append('    <g class="hero-l1" aria-label="Layer 1: Harmless Decoy Cover Sheet">')
    body.append(
        iso_slab_edges(
            stack_cx, cy_l1, 2.8, palette.bg_canvas, palette.rule_faint, palette.line_primary, 0.75
        )
    )
    body.append(
        f'      <polygon points="{iso_poly_str(stack_cx, cy_l1, cover_sheet)}" '
        f'fill="{palette.bg_plate}" fill-opacity="0.90" '
        f'stroke="{palette.line_primary}" stroke-width="1.15" stroke-linejoin="miter" />'
    )
    # Crisp folded document corner
    body.append(
        f'      <polygon points="{iso_poly_str(stack_cx, cy_l1, cover_fold)}" '
        f'fill="{palette.bg_canvas}" stroke="{palette.line_primary}" stroke-width="0.9" />'
    )
    # Innocent decoy invoice typography bars inside Layer 1
    body.append(iso_line(stack_cx, cy_l1, -0.74, -0.64, 0.16, -0.64, palette.line_primary, 1.4))
    body.append(iso_line(stack_cx, cy_l1, -0.74, -0.34, 0.56, -0.34, palette.line_secondary, 0.9))
    body.append(iso_line(stack_cx, cy_l1, -0.74, -0.10, 0.42, -0.10, palette.line_secondary, 0.85))
    body.append(iso_line(stack_cx, cy_l1, -0.74, 0.16, 0.62, 0.16, palette.rule_strong, 0.85))
    body.append(iso_line(stack_cx, cy_l1, -0.74, 0.40, 0.34, 0.40, palette.rule_strong, 0.85))
    # Subtle sage verification tick mark stamped on decoy cover surface
    tx_s, ty_s = iso_pt(stack_cx, cy_l1, 0.52, 0.58)
    body.append(
        f'      <circle cx="{tx_s:.1f}" cy="{ty_s:.1f}" r="5.5" fill="none" '
        f'stroke="{palette.signal_sage}" stroke-width="0.9" />'
    )
    body.append(
        f'      <path d="M {tx_s - 2.6:.1f} {ty_s + 0.2:.1f} L {tx_s - 0.6:.1f} {ty_s + 2.2:.1f} '
        f'L {tx_s + 3.0:.1f} {ty_s - 2.0:.1f}" fill="none" '
        f'stroke="{palette.signal_sage}" stroke-width="1.0" />'
    )
    body.append("    </g>")

    # Quiet sage decoy stamp above Layer 1 (non-overlapping top-right triangle of stack)
    body.append('    <g aria-label="VirusTotal 0 of 63 Decoy Stamp">')
    body.append(
        f'      <rect x="302" y="52" width="118" height="18" rx="0" fill="{palette.bg_canvas}" '
        f'stroke="{palette.signal_sage}" stroke-width="0.85" />'
    )
    body.append(
        f'      <circle cx="312" cy="61" r="2.2" fill="{palette.signal_sage}" />'
    )
    body.append(
        f'      <text x="320" y="64.3" class="t-mono" font-size="9.5" font-weight="600" '
        f'letter-spacing="0.45" fill="{palette.signal_sage}">DECOY · VT 0/63</text>'
    )
    body.append(
        f'      <path d="M 302 61 L 288 61 L 278 72" fill="none" '
        f'stroke="{palette.signal_sage}" stroke-width="0.75" stroke-dasharray="2 2" />'
    )
    body.append("    </g>")

    # ---- ANIMATED HORIZONTAL X-RAY INSPECTION SLICE PLANE (rests on Layer 4) ----
    body.append('    <g class="hero-xray" aria-hidden="true">')
    body.append(
        f'      <polygon points="{iso_poly_str(stack_cx, cy_l4, full_sheet, scale=1.08)}" '
        f'fill="{palette.signal_vermilion}" fill-opacity="{xray_wash_op}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.05" stroke-dasharray="6 3" />'
    )
    # Horizontal laser plane hairline + left Z-axis elevation pointer caret
    body.append(
        f'      <line x1="106" y1="{cy_l4:.1f}" x2="390" y2="{cy_l4:.1f}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="0.85" stroke-opacity="0.75" />'
    )
    body.append(
        f'      <polygon points="104,{cy_l4:.1f} 98,{cy_l4 - 3.2:.1f} 98,{cy_l4 + 3.2:.1f}" '
        f'fill="{palette.signal_vermilion}" />'
    )
    body.append("    </g>")
    body.append("  </g>")

    # --- MONOTONIC NON-CROSSING CAD LEADER LINES (stack -> right callouts) ---
    body.append('  <g aria-hidden="true">')
    # Leader 1: L1 Cover (366, 94) -> (460, 94) -> (460, 78) -> (486, 78)
    body.append(
        f'    <path d="M 366 94 L 460 94 L 460 78 L 486 78" fill="none" '
        f'stroke="{palette.rule_strong}" stroke-width="0.85" />'
    )
    body.append(f'    <circle cx="366" cy="94" r="1.7" fill="{palette.rule_strong}" />')
    body.append(f'    <circle class="hero-dot-p1" cx="486" cy="78" r="2.4" fill="{palette.signal_sage}" />')

    # Leader 2: L3 /ObjStm (386, 173) -> (452, 173) -> (452, 124) -> (486, 124)
    body.append(
        f'    <path d="M 386 173 L 452 173 L 452 124 L 486 124" fill="none" '
        f'stroke="{palette.rule_strong}" stroke-width="0.85" />'
    )
    body.append(f'    <circle cx="386" cy="173" r="1.7" fill="{palette.rule_strong}" />')
    body.append(f'    <circle class="hero-dot-p2" cx="486" cy="124" r="2.4" fill="{palette.ink_primary}" />')

    # Leader 3 (VERMILION HERO): L4 /JS Payload (366, 208) -> (468, 208) -> (468, 170) -> (486, 170)
    body.append(
        f'    <path d="M 366 208 L 468 208 L 468 170 L 486 170" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.15" />'
    )
    body.append(f'    <circle cx="366" cy="208" r="1.9" fill="{palette.signal_vermilion}" />')
    body.append(
        f'    <circle class="hero-dot-p3" cx="486" cy="170" r="2.8" fill="{palette.signal_vermilion}" />'
    )

    # Leader 4 + animated IOC extraction vector pulse: L5 IOCs (366, 245) -> (476, 245) -> (476, 214) -> (486, 214)
    ioc_path = "M 366 245 L 476 245 L 476 214 L 486 214"
    body.append(
        f'    <path d="{ioc_path}" fill="none" stroke="{palette.rule_strong}" stroke-width="0.85" />'
    )
    body.append(
        f'    <path class="hero-ioc-pulse" d="{ioc_path}" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.35" />'
    )
    body.append(f'    <circle cx="366" cy="245" r="1.7" fill="{palette.signal_vermilion}" />')
    body.append(
        f'    <circle class="hero-dot-p4" cx="486" cy="214" r="2.4" fill="{palette.signal_vermilion}" />'
    )
    # Tiny IOC indicator label along the bottom extraction rail
    body.append(
        f'    <text x="418" y="257" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.4" fill="{palette.ink_callout}">URL · IP · DOM</text>'
    )
    body.append("  </g>")

    # --- RIGHT-CENTER: PROGRESSIVE-DISCLOSURE CAD CALLOUTS + VERNIER RISK SCALE ---
    callouts = (
        (
            0,
            78,
            "P-01",
            "DECOY COVER · VT 0/63",
            "clean visual lure · zero AV hits",
            palette.signal_sage,
            palette.ink_primary,
            palette.ink_muted,
        ),
        (
            1,
            124,
            "P-02",
            "FLATE /ObjStm STREAM",
            "compressed objects + /OpenAction",
            palette.ink_callout,
            palette.ink_primary,
            palette.ink_muted,
        ),
        (
            2,
            170,
            "P-03",
            "OBFUSCATED /JS EVASION",
            "semantic decode · sandbox bypass",
            palette.signal_vermilion,
            palette.signal_vermilion,
            palette.ink_secondary,
        ),
        (
            3,
            214,
            "P-04",
            "IOC & RISK SCORING",
            "URLs · IPs · domains · snippets",
            palette.ink_callout,
            palette.ink_primary,
            palette.ink_muted,
        ),
    )

    body.append('  <g aria-label="Progressive-Disclosure CAD Telemetry Callouts">')
    for idx, cy_co, code, heading, sub, code_col, head_col, sub_col in callouts:
        body.append(f'    <g clip-path="url(#hero-callout-clip-{idx}-{theme})">')
        body.append(
            f'      <text x="496" y="{cy_co + 3.2:.1f}" class="t-mono" font-size="9.5" '
            f'font-weight="700" letter-spacing="0.5" fill="{code_col}">{esc(code)}</text>'
        )
        body.append(
            f'      <text x="534" y="{cy_co + 3.2:.1f}" class="t-mono" font-size="10.2" '
            f'font-weight="700" letter-spacing="0.45" fill="{head_col}">{esc(heading)}</text>'
        )
        body.append(
            f'      <text x="534" y="{cy_co + 18.2:.1f}" class="t-mono" font-size="9.5" '
            f'fill="{sub_col}">{esc(sub)}</text>'
        )
        body.append("    </g>")
        # Vermilion drafting cursor sweeping across each callout on entrance
        body.append(
            f'    <rect class="co-cursor co-cursor-{idx}" x="496" y="{cy_co - 6:.1f}" '
            f'width="2.2" height="12" rx="0" fill="{palette.signal_vermilion}" aria-hidden="true" />'
        )
    body.append("  </g>")

    # Architectural Risk Meter Readout (pure hairline drafting scale, NO chunky SaaS bars)
    body.append('  <g aria-label="Architectural Risk Verdict Scale: 95 out of 100">')
    body.append(
        f'    <line x1="496" y1="244" x2="812" y2="244" stroke="{palette.rule_subtle}" stroke-width="0.75" />'
    )
    body.append(
        f'    <text x="496" y="264" class="t-mono" font-size="10" letter-spacing="1.15" '
        f'fill="{palette.ink_callout}">VERDICT</text>'
    )
    body.append(
        f'    <text class="t-mono hero-verdict-score" x="812" y="265" text-anchor="end" '
        f'font-size="14.5" font-weight="700" letter-spacing="0.7" fill="{palette.signal_vermilion}">'
        "95 / 100</text>"
    )
    # Vernier drafting axis: x=496..812 (width=316px; 95% = 300.2px -> x=796.2)
    scale_x0, scale_w, scale_y = 496.0, 316.0, 276.0
    score_len = round(scale_w * 0.95, 1)
    score_x = round(scale_x0 + score_len, 1)
    body.append(
        f'    <line x1="{scale_x0:.1f}" y1="{scale_y:.1f}" x2="{scale_x0 + scale_w:.1f}" y2="{scale_y:.1f}" '
        f'stroke="{palette.rule_strong}" stroke-width="0.8" />'
    )
    vernier_ticks = []
    for step in range(0, 11):
        tx = scale_x0 + (scale_w * step / 10.0)
        h_up = 4.2 if step in (0, 5, 10) else 2.4
        vernier_ticks.append(f"M {tx:.1f} {scale_y - h_up:.1f} L {tx:.1f} {scale_y + 2.4:.1f}")
    body.append(
        f'    <path d="{" ".join(vernier_ticks)}" stroke="{palette.rule_strong}" stroke-width="0.7" />'
    )
    # Razor-sharp vermilion needle trace + hairline target diamond at 95/100
    body.append(
        f'    <rect class="hero-vernier-bar" x="{scale_x0:.1f}" y="{scale_y - 1.1:.1f}" '
        f'width="{score_len:.1f}" height="2.2" rx="0" fill="{palette.signal_vermilion}" />'
    )
    body.append(
        f'    <line x1="{score_x:.1f}" y1="{scale_y - 5.2:.1f}" x2="{score_x:.1f}" y2="{scale_y + 5.2:.1f}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.2" />'
    )
    body.append(
        f'    <polygon points="{score_x:.1f},{scale_y - 3.2:.1f} {score_x + 3.2:.1f},{scale_y:.1f} '
        f'{score_x:.1f},{scale_y + 3.2:.1f} {score_x - 3.2:.1f},{scale_y:.1f}" '
        f'fill="{palette.signal_vermilion}" />'
    )
    body.append(
        f'    <text x="496" y="295" class="t-mono" font-size="9.5" letter-spacing="0.42" '
        f'fill="{palette.ink_secondary}">STATIC STRUCTURAL TRIAGE · AV BYPASS CAUGHT</text>'
    )
    body.append("  </g>")

    # --- BOTTOM EDITORIAL STRIP (y=308..384) ---
    body.append('  <g aria-label="Editorial Summary">')
    body.append(
        f'    <line x1="24" y1="308" x2="816" y2="308" stroke="{palette.rule_subtle}" stroke-width="0.8" />'
    )
    body.append(
        f'    <text x="28" y="331" class="t-sans" font-size="14" font-weight="600" '
        f'fill="{palette.ink_primary}">Reusable AI Agent Skills for defensive security operations.</text>'
    )
    body.append(
        f'    <text x="28" y="350" class="t-sans" font-size="12.5" '
        f'fill="{palette.ink_secondary}">Catching 0/63 AV-bypassing threats through structural analysis.</text>'
    )
    body.append(
        f'    <text x="28" y="369" class="t-mono" font-size="9.5" letter-spacing="0.35" '
        f'fill="{palette.ink_muted}">NLx64 · pdf-triage-plus · Claude Code · Codex · GitHub Copilot</text>'
    )
    # Architectural Legend: ▲ Dissection  ■ Deobfuscation  ● Guardrails
    body.append(glyph_triangle(548.0, 365.5, 6.2, palette.signal_vermilion))
    body.append(
        f'    <text x="556" y="369" class="t-mono" font-size="9.5" '
        f'fill="{palette.ink_secondary}">Dissection</text>'
    )
    body.append(glyph_square(638.0, 365.5, 5.8, palette.ink_primary))
    body.append(
        f'    <text x="646" y="369" class="t-mono" font-size="9.5" '
        f'fill="{palette.ink_secondary}">Deobfuscation</text>'
    )
    body.append(glyph_circle(744.0, 365.5, 6.0, palette.signal_sage))
    body.append(
        f'    <text x="752" y="369" class="t-mono" font-size="9.5" '
        f'fill="{palette.ink_secondary}">Guardrails</text>'
    )
    body.append("  </g>")

    return svg_document(
        spec=spec,
        title="CyberSec-Skills — Exploded Isometric X-Ray Dissection of an Infected PDF (VT 0/63 to 95/100 Risk)",
        desc=(
            "Architectural exploded 5-layer isometric technical dissection of an AV-bypassing "
            "PDF (invoice_2026.pdf) showing a decoy VT 0/63 cover, PDF Catalog and OpenAction, "
            "decompressing FlateDecode ObjStm stream, obfuscated JavaScript evasion payload "
            "caught by an X-ray scan slice, and 95/100 structural risk scoring with IOC extraction."
        ),
        style_css=style_css,
        defs_body=defs_body,
        body="\n".join(body),
        reduced_motion_rules=reduced_motion_rules,
    )


# ---------------------------------------------------------------------------
# PLATE 2: ABOUT-SKILL (840 x 340, rx="0")
# LIVE 5-STAGE DISSECTION RIBBON + ASYMMETRIC SWISS SPEC SHEET
# ---------------------------------------------------------------------------


def _stage_micro_icon(stage_idx: int, cx: float, cy: float, stroke: str, accent: str) -> str:
    """Bespoke minimalist drafting micro-icon inside each of the 5 ribbon crosshair nodes."""
    if stage_idx == 0:  # 01 PARSE — document tree brackets
        return (
            f'      <path d="M {cx - 4:.1f} {cy - 4.5:.1f} L {cx - 4:.1f} {cy + 4.5:.1f} '
            f'M {cx - 4:.1f} {cy - 2:.1f} L {cx + 4:.1f} {cy - 2:.1f} '
            f'M {cx - 4:.1f} {cy + 2.5:.1f} L {cx + 2.5:.1f} {cy + 2.5:.1f}" '
            f'fill="none" stroke="{stroke}" stroke-width="1.1" />'
        )
    if stage_idx == 1:  # 02 DECOMPRESS — expanding layer chevrons
        return (
            f'      <path d="M {cx - 5:.1f} {cy - 1.2:.1f} L {cx:.1f} {cy - 4.8:.1f} L {cx + 5:.1f} {cy - 1.2:.1f} '
            f'M {cx - 5:.1f} {cy + 1.8:.1f} L {cx:.1f} {cy + 5.2:.1f} L {cx + 5:.1f} {cy + 1.8:.1f}" '
            f'fill="none" stroke="{stroke}" stroke-width="1.1" />'
        )
    if stage_idx == 2:  # 03 DEOBFUSCATE — decoded < / > code glyphs
        return (
            f'      <path d="M {cx - 3.5:.1f} {cy - 3.5:.1f} L {cx - 6.5:.1f} {cy:.1f} L {cx - 3.5:.1f} {cy + 3.5:.1f} '
            f'M {cx + 3.5:.1f} {cy - 3.5:.1f} L {cx + 6.5:.1f} {cy:.1f} L {cx + 3.5:.1f} {cy + 3.5:.1f} '
            f'M {cx + 1.2:.1f} {cy - 4.2:.1f} L {cx - 1.2:.1f} {cy + 4.2:.1f}" '
            f'fill="none" stroke="{stroke}" stroke-width="1.05" />'
        )
    if stage_idx == 3:  # 04 DETECT — evasion reticle eye/shield
        return (
            f'      <polygon points="{cx:.1f},{cy - 5.2:.1f} {cx + 5.2:.1f},{cy:.1f} '
            f'{cx:.1f},{cy + 5.2:.1f} {cx - 5.2:.1f},{cy:.1f}" fill="none" '
            f'stroke="{stroke}" stroke-width="1.05" />\n'
            f'      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="1.8" fill="{accent}" />'
        )
    # 05 SCORE — vermilion verdict core target
    return (
        f'      <rect x="{cx - 4.2:.1f}" y="{cy - 4.2:.1f}" width="8.4" height="8.4" rx="0" '
        f'fill="none" stroke="{accent}" stroke-width="1.15" />\n'
        f'      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="2.2" fill="{accent}" />'
    )


def render_about_skill(palette: ThemePalette) -> str:
    spec = CanvasSpec(width=840, height=340)
    theme = palette.name
    is_dark = theme == "dark"
    grid_op = "0.28" if is_dark else "0.40"

    rail_y = 104.0
    rail_x0, rail_x1 = 44.0, 796.0
    rail_len = rail_x1 - rail_x0  # 752px
    node_xs = (104.0, 262.0, 420.0, 578.0, 736.0)

    defs_body = f"""    <pattern id="about-grid-{theme}" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{palette.rule_faint}" stroke-width="0.6" />
    </pattern>
    <clipPath id="about-ribbon-clip-{theme}">
      <rect x="24" y="39" width="792" height="162" />
    </clipPath>"""

    style_css = f"""
      @keyframes ribbon-pulse-travel {{
        0% {{ stroke-dashoffset: 780; opacity: 0.25; }}
        6% {{ opacity: 1; }}
        86% {{ stroke-dashoffset: -40; opacity: 1; }}
        96%, 100% {{ stroke-dashoffset: -80; opacity: 0; }}
      }}
      @keyframes ribbon-ring-0 {{
        0%, 6%, 24%, 100% {{ opacity: 0.18; transform: scale(1.0); }}
        11%, 17% {{ opacity: 1; transform: scale(1.08); }}
      }}
      @keyframes ribbon-ring-1 {{
        0%, 22%, 41%, 100% {{ opacity: 0.18; transform: scale(1.0); }}
        28%, 34% {{ opacity: 1; transform: scale(1.08); }}
      }}
      @keyframes ribbon-ring-2 {{
        0%, 39%, 58%, 100% {{ opacity: 0.18; transform: scale(1.0); }}
        45%, 51% {{ opacity: 1; transform: scale(1.08); }}
      }}
      @keyframes ribbon-ring-3 {{
        0%, 56%, 75%, 100% {{ opacity: 0.18; transform: scale(1.0); }}
        62%, 68% {{ opacity: 1; transform: scale(1.08); }}
      }}
      @keyframes ribbon-ring-4 {{
        0%, 73%, 96%, 100% {{ opacity: 0.35; transform: scale(1.0); }}
        79%, 89% {{ opacity: 1; transform: scale(1.10); }}
      }}
      @keyframes handshake-bus-flow {{
        0% {{ stroke-dashoffset: 96; opacity: 0.35; }}
        45% {{ stroke-dashoffset: 0; opacity: 1; }}
        85% {{ stroke-dashoffset: -72; opacity: 0.55; }}
        100% {{ stroke-dashoffset: -96; opacity: 0.35; }}
      }}
      @keyframes handshake-dot-pulse {{
        0%, 100% {{ opacity: 0.55; transform: scale(0.9); }}
        50% {{ opacity: 1; transform: scale(1.18); }}
      }}
      .ribbon-pulse {{
        stroke-dasharray: 46 740;
        animation: ribbon-pulse-travel {MOTION["cycle"]} linear infinite;
      }}
      .ribbon-ring {{
        transform-box: fill-box;
        transform-origin: center;
      }}
      .ribbon-ring-0 {{ animation: ribbon-ring-0 {MOTION["cycle"]} {EASE_OUT} infinite; }}
      .ribbon-ring-1 {{ animation: ribbon-ring-1 {MOTION["cycle"]} {EASE_OUT} infinite; }}
      .ribbon-ring-2 {{ animation: ribbon-ring-2 {MOTION["cycle"]} {EASE_OUT} infinite; }}
      .ribbon-ring-3 {{ animation: ribbon-ring-3 {MOTION["cycle"]} {EASE_OUT} infinite; }}
      .ribbon-ring-4 {{ animation: ribbon-ring-4 {MOTION["cycle"]} {EASE_OUT} infinite; }}
      .handshake-pulse {{
        stroke-dasharray: 18 78;
        animation: handshake-bus-flow {MOTION["cycle"]} linear infinite;
      }}
      .handshake-dot {{
        transform-box: fill-box;
        transform-origin: center;
        animation: handshake-dot-pulse {MOTION["pulse"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .ribbon-ring, .handshake-dot {
          transform: none !important;
          opacity: 0.9 !important;
        }
        .ribbon-pulse, .handshake-pulse {
          stroke-dasharray: none !important;
          stroke-dashoffset: 0 !important;
          opacity: 0.35 !important;
        }
    """.strip()

    body: list[str] = [
        plate_backdrop(spec, palette),
        registration_marks(spec, palette, inset=12),
    ]

    # --- TOP HEADER STRIP (y=0..38) ---
    body.append('  <g aria-label="About Plate Header">')
    body.append(
        f'    <text x="28" y="25" class="t-mono" font-size="9.5" letter-spacing="0.85" '
        f'fill="{palette.ink_callout}">FIG. 02 · HOW PDF-TRIAGE-PLUS WORKS</text>'
    )
    body.append(
        f'    <text x="812" y="25" text-anchor="end" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.75" fill="{palette.ink_muted}">5-STAGE STATIC DISSECTION · AGENTSKILLS.IO</text>'
    )
    body.append(
        f'    <line x1="24" y1="38" x2="816" y2="38" stroke="{palette.rule_subtle}" stroke-width="0.8" />'
    )
    body.append("  </g>")

    # Subtle drafting grid in Upper Ribbon Zone only
    body.append(f'  <g clip-path="url(#about-ribbon-clip-{theme})" aria-hidden="true">')
    body.append(
        f'    <rect x="24" y="39" width="792" height="162" fill="url(#about-grid-{theme})" opacity="{grid_op}" />'
    )
    body.append("  </g>")

    # --- UPPER ZONE (y=44..198): 5-STAGE CHRONOLOGICAL DISSECTION RIBBON ---
    body.append('  <g aria-label="Five-Stage Chronological PDF Dissection Ribbon">')

    # Main horizontal drafting rail + fine ticks + endcap vertical bars
    body.append(
        f'    <line x1="{rail_x0:.1f}" y1="{rail_y:.1f}" x2="{rail_x1:.1f}" y2="{rail_y:.1f}" '
        f'stroke="{palette.rule_strong}" stroke-width="1.0" />'
    )
    body.append(
        f'    <line x1="{rail_x0:.1f}" y1="{rail_y - 6:.1f}" x2="{rail_x0:.1f}" y2="{rail_y + 6:.1f}" '
        f'stroke="{palette.line_secondary}" stroke-width="1.0" />'
    )
    body.append(
        f'    <line x1="{rail_x1:.1f}" y1="{rail_y - 6:.1f}" x2="{rail_x1:.1f}" y2="{rail_y + 6:.1f}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.1" />'
    )

    # Subtle ruler ticks + midpoint directional chevrons between stages
    mid_ticks: list[str] = []
    for idx in range(4):
        mid_x = (node_xs[idx] + node_xs[idx + 1]) / 2.0
        # Directional chevron > on the rail
        mid_ticks.append(
            f"M {mid_x - 3.5:.1f} {rail_y - 3.8:.1f} L {mid_x + 1.5:.1f} {rail_y:.1f} "
            f"L {mid_x - 3.5:.1f} {rail_y + 3.8:.1f}"
        )
        # Fine drafting ticks flanking chevron
        for dx in (-30.0, -18.0, 18.0, 30.0):
            mid_ticks.append(
                f"M {mid_x + dx:.1f} {rail_y - 2.4:.1f} L {mid_x + dx:.1f} {rail_y + 2.4:.1f}"
            )
    body.append(
        f'    <path d="{" ".join(mid_ticks)}" fill="none" stroke="{palette.rule_strong}" stroke-width="0.8" />'
    )

    # Live animated vermilion inspection pulse traveling across the entire rail
    body.append(
        f'    <path class="ribbon-pulse" d="M {rail_x0:.1f} {rail_y:.1f} L {rail_x1:.1f} {rail_y:.1f}" '
        f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="2.1" />'
    )

    stages = (
        ("01", "PARSE", "PDF Structure", "/Catalog · /OpenAction", "xref & object tree", False),
        ("02", "DECOMPRESS", "Object Streams", "FlateDecode unpack", "nested /ObjStm layers", False),
        ("03", "DEOBFUSCATE", "JS / ActionScript", "semantic decode", "packed string resolve", False),
        ("04", "DETECT", "Evasion Hooks", "sandbox checks", "prompt firewall", False),
        ("05", "SCORE", "95/100 Verdict", "IOCs · code snippets", "HITL triage actions", True),
    )

    for idx, (num, verb, title, detail1, detail2, is_verdict) in enumerate(stages):
        cx = node_xs[idx]
        ring_stroke = palette.signal_vermilion if is_verdict else palette.line_primary
        verb_col = palette.signal_vermilion if is_verdict else palette.ink_primary
        title_col = palette.signal_vermilion if is_verdict else palette.ink_primary

        body.append(f'    <g aria-label="Stage {num}: {verb} — {title}">')
        # Upper stage code + verb (above rail, y=68)
        body.append(
            f'      <text x="{cx:.1f}" y="68" text-anchor="middle" class="t-mono" '
            f'font-size="10.2" font-weight="700" letter-spacing="0.55" fill="{verb_col}">'
            f'<tspan fill="{palette.signal_vermilion if is_verdict else palette.ink_callout}">{num}</tspan>'
            f"\u00a0{esc(verb)}</text>"
        )
        # Thin vertical leader tick from label down to crosshair ring
        body.append(
            f'      <line x1="{cx:.1f}" y1="74" x2="{cx:.1f}" y2="{rail_y - 18:.1f}" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.75" />'
        )
        # Crosshair target node centered on the horizontal rail
        body.append(
            f'      <circle cx="{cx:.1f}" cy="{rail_y:.1f}" r="13.5" '
            f'fill="{palette.bg_canvas}" stroke="{ring_stroke}" stroke-width="1.0" />'
        )
        # 4 cardinal crosshair arms
        body.append(
            f'      <path d="M {cx:.1f} {rail_y - 17.5:.1f} L {cx:.1f} {rail_y - 13.5:.1f} '
            f'M {cx:.1f} {rail_y + 13.5:.1f} L {cx:.1f} {rail_y + 17.5:.1f} '
            f'M {cx - 17.5:.1f} {rail_y:.1f} L {cx - 13.5:.1f} {rail_y:.1f} '
            f'M {cx + 13.5:.1f} {rail_y:.1f} L {cx + 17.5:.1f} {rail_y:.1f}" '
            f'stroke="{palette.rule_strong}" stroke-width="0.8" />'
        )
        # Animated vermilion outer flare ring synced to pulse pass
        body.append(
            f'      <circle class="ribbon-ring ribbon-ring-{idx}" cx="{cx:.1f}" cy="{rail_y:.1f}" '
            f'r="16.2" fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.45" />'
        )
        # Bespoke geometric micro-icon inside node
        body.append(_stage_micro_icon(idx, cx, rail_y, palette.line_primary, palette.signal_vermilion))

        # Lower stage title & technical sublines (below rail)
        body.append(
            f'      <text x="{cx:.1f}" y="138" text-anchor="middle" class="t-sans" '
            f'font-size="11.5" font-weight="600" fill="{title_col}">{esc(title)}</text>'
        )
        body.append(
            f'      <text x="{cx:.1f}" y="155" text-anchor="middle" class="t-mono" '
            f'font-size="9.5" fill="{palette.ink_secondary}">{esc(detail1)}</text>'
        )
        body.append(
            f'      <text x="{cx:.1f}" y="169" text-anchor="middle" class="t-mono" '
            f'font-size="9.5" fill="{palette.ink_muted}">{esc(detail2)}</text>'
        )
        body.append("    </g>")

    # Ribbon bottom intake/output datum captions
    body.append(
        f'    <text x="28" y="191" class="t-mono" font-size="9.5" letter-spacing="0.55" '
        f'fill="{palette.ink_callout}">INPUT: UNTRUSTED PDF ARTIFACT</text>'
    )
    body.append(
        f'    <text x="812" y="191" text-anchor="end" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.55" fill="{palette.ink_callout}">OUTPUT: QUANTIFIED TRIAGE VERDICT</text>'
    )
    body.append("  </g>")

    # --- HORIZONTAL & VERTICAL HAIRLINE DIVIDERS (NO BOXES!) ---
    body.append('  <g aria-hidden="true">')
    body.append(
        f'    <line x1="24" y1="202" x2="816" y2="202" stroke="{palette.rule_subtle}" stroke-width="0.8" />'
    )
    body.append(
        f'    <line x1="436" y1="212" x2="436" y2="326" stroke="{palette.rule_subtle}" stroke-width="0.75" />'
    )
    body.append("  </g>")

    # --- LOWER LEFT COLUMN (x=28..418): HOW AN AGENT SKILL RUNS ---
    body.append('  <g aria-label="How an Agent Skill Runs on agentskills.io">')
    body.append(glyph_square(31.5, 220.5, 6.0, palette.signal_vermilion))
    body.append(
        f'    <text x="41" y="224" class="t-mono" font-size="10" font-weight="700" '
        f'letter-spacing="0.7" fill="{palette.ink_primary}">HOW AN AGENT SKILL RUNS</text>'
    )
    body.append(
        f'    <text x="418" y="224" text-anchor="end" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.55" fill="{palette.signal_slate}">AGENTSKILLS.IO</text>'
    )
    body.append(
        f'    <text x="28" y="244" class="t-sans" font-size="10.8" fill="{palette.ink_secondary}">'
        "Portable SKILL.md pairs YAML frontmatter with structured</text>"
    )
    body.append(
        f'    <text x="28" y="259" class="t-sans" font-size="10.8" fill="{palette.ink_secondary}">'
        "defensive playbooks — drop directly into your coding agent.</text>"
    )

    # Compact unboxed architectural protocol handshake schematic (y=274..322)
    # Left source spec hairline frame (SKILL.md)
    body.append(
        f'    <rect x="28" y="276" width="114" height="44" rx="0" fill="{palette.bg_plate}" '
        f'stroke="{palette.rule_strong}" stroke-width="0.85" />'
    )
    body.append(
        f'    <rect x="28" y="276" width="2.2" height="44" rx="0" fill="{palette.signal_vermilion}" />'
    )
    body.append(
        f'    <text x="40" y="294" class="t-mono" font-size="10.2" font-weight="700" '
        f'fill="{palette.ink_primary}">SKILL.md</text>'
    )
    body.append(
        f'    <text x="40" y="310" class="t-mono" font-size="9.5" '
        f'fill="{palette.ink_muted}">YAML + Playbook</text>'
    )

    # Protocol handshake bus from x=142 to x=224 splitting to 3 agent rows (y=282, 298, 314)
    bus_path = "M 142 298 L 210 298 M 210 282 L 210 314 M 210 282 L 226 282 M 210 298 L 226 298 M 210 314 L 226 314"
    body.append(
        f'    <path d="{bus_path}" fill="none" stroke="{palette.rule_strong}" stroke-width="0.85" />'
    )
    body.append(
        f'    <path class="handshake-pulse" d="M 142 298 L 226 298" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.6" />'
    )
    body.append(
        f'    <circle class="handshake-dot" cx="176" cy="298" r="2.7" fill="{palette.signal_sage}" />'
    )
    body.append(
        f'    <text x="176" y="288" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'fill="{palette.ink_callout}">SPEC</text>'
    )

    # 3 unboxed typographic agent rows
    agent_rows = (
        (282, "Claude Code", "~/.claude/skills"),
        (298, "Codex", "open standard"),
        (314, "GitHub Copilot", "portable dir"),
    )
    for ay, agent_name, agent_meta in agent_rows:
        body.append(
            f'    <circle cx="226" cy="{ay}" r="1.8" fill="{palette.line_primary}" />'
        )
        body.append(
            f'    <text x="235" y="{ay + 3.4:.1f}" class="t-mono" font-size="9.8" font-weight="600" '
            f'fill="{palette.ink_primary}">{esc(agent_name)}</text>'
        )
        body.append(
            f'    <text x="418" y="{ay + 3.4:.1f}" text-anchor="end" class="t-mono" font-size="9.5" '
            f'fill="{palette.ink_muted}">{esc(agent_meta)}</text>'
        )
    body.append("  </g>")

    # --- LOWER RIGHT COLUMN (x=456..812): OUTPUTS & SECURITY GUARDRAILS ---
    body.append('  <g aria-label="Outputs and Security Guardrails">')
    body.append(glyph_circle(459.5, 220.5, 6.0, palette.signal_sage))
    body.append(
        f'    <text x="469" y="224" class="t-mono" font-size="10" font-weight="700" '
        f'letter-spacing="0.7" fill="{palette.ink_primary}">OUTPUTS &amp; SECURITY GUARDRAILS</text>'
    )
    body.append(
        f'    <text x="812" y="224" text-anchor="end" class="t-mono" font-size="9.5" '
        f'font-weight="700" letter-spacing="0.6" fill="{palette.signal_sage}">HITL</text>'
    )

    # Sub-block A: Structured Outputs (exact outputs from pdf-triage-plus/SKILL.md)
    body.append(
        f'    <text x="456" y="242" class="t-mono" font-size="9.5" letter-spacing="0.7" '
        f'fill="{palette.ink_callout}">TRIAGE OUTPUTS</text>'
    )
    outputs_grid = (
        (456, 257, "Risk score + reasoning"),
        (638, 257, "URLs, IPs & domains"),
        (456, 272, "Suspicious code snippets"),
        (638, 272, "Recommended actions"),
    )
    for ox, oy, otext in outputs_grid:
        body.append(
            f'    <rect x="{ox}" y="{oy - 5.4:.1f}" width="3.8" height="3.8" rx="0" '
            f'fill="{palette.signal_vermilion}" />'
        )
        body.append(
            f'    <text x="{ox + 9}" y="{oy}" class="t-mono" font-size="9.5" '
            f'fill="{palette.ink_secondary}">{esc(otext)}</text>'
        )

    # Subtle hairline sub-divider
    body.append(
        f'    <line x1="456" y1="282" x2="812" y2="282" stroke="{palette.rule_faint}" stroke-width="0.75" />'
    )

    # Sub-block B: 3 Core Security Guardrails
    body.append(
        f'    <text x="456" y="295" class="t-mono" font-size="9.5" letter-spacing="0.7" '
        f'fill="{palette.ink_callout}">ENFORCED GUARDRAILS</text>'
    )
    controls = (
        (456, palette.signal_vermilion, "Prompt Isolation", "untrusted input"),
        (578, palette.signal_sage, "Human Verification", "audit score/IOCs"),
        (712, palette.signal_slate, "Approval Gates", "HITL actions"),
    )
    for gx, gcol, gtitle, gsub in controls:
        body.append(f'    <circle cx="{gx + 3}" cy="307.5" r="2.3" fill="{gcol}" />')
        body.append(
            f'    <text x="{gx + 10}" y="311" class="t-mono" font-size="9.5" font-weight="600" '
            f'fill="{palette.ink_primary}">{esc(gtitle)}</text>'
        )
        body.append(
            f'    <text x="{gx + 10}" y="324" class="t-mono" font-size="9.5" '
            f'fill="{palette.ink_muted}">{esc(gsub)}</text>'
        )
    body.append("  </g>")

    return svg_document(
        spec=spec,
        title="CyberSec-Skills — How pdf-triage-plus Works (5-Stage Dissection Ribbon & Spec Sheet)",
        desc=(
            "Chronological 5-stage PDF structural dissection workflow (Parse, Decompress, "
            "Deobfuscate, Detect, Score) paired with an architectural spec sheet detailing "
            "how portable agentskills.io SKILL.md workflows run across Claude Code, Codex, "
            "and GitHub Copilot with structured outputs and HITL security guardrails."
        ),
        style_css=style_css,
        defs_body=defs_body,
        body="\n".join(body),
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
# SLIM ARCHITECTURAL SECTION HEADER BARS (840 x 34, rx="0")
# ---------------------------------------------------------------------------


def render_section_bar(
    code: str,
    title: str,
    meta: str,
    glyph: str,
    accent: str,
    palette: ThemePalette,
    desc: str | None = None,
) -> str:
    spec = CanvasSpec(width=840, height=34)
    accent_col = resolve_accent(palette, accent)

    style_css = f"""
      @keyframes sec-trace-glide {{
        0% {{ stroke-dashoffset: 0; opacity: 0; }}
        8% {{ opacity: 0.9; }}
        84% {{ stroke-dashoffset: -793; opacity: 0.9; }}
        94%, 100% {{ stroke-dashoffset: -793; opacity: 0; }}
      }}
      .sec-trace {{
        stroke-dasharray: 44 800;
        animation: sec-trace-glide {MOTION["cycle"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .sec-trace {
          opacity: 0 !important;
        }
    """.strip()

    body = "\n".join(
        [
            f'  <rect x="0" y="0" width="{spec.width}" height="{spec.height}" rx="0" '
            f'fill="{palette.bg_canvas}" />',
            f'  <rect x="0.4" y="0.4" width="{spec.width - 0.8:.1f}" '
            f'height="{spec.height - 0.8:.1f}" rx="0" fill="none" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.8" />',
            '  <g aria-hidden="true">',
            f'    <rect x="0" y="0" width="2.5" height="{spec.height}" rx="0" '
            f'fill="{accent_col}" />',
            f'    <path d="M 2.5 0.4 L 7.5 0.4 M 2.5 33.6 L 7.5 33.6" fill="none" '
            f'stroke="{accent_col}" stroke-width="0.9" />',
            f'    <path d="M 834.6 0.4 L 839.6 0.4 L 839.6 5.4 '
            f'M 834.6 33.6 L 839.6 33.6 L 839.6 28.6" fill="none" '
            f'stroke="{palette.rule_strong}" stroke-width="0.85" />',
            glyph_by_kind(glyph, 21.0, 17.0, 6.0, accent_col),
            f'    <line class="sec-trace" x1="2.5" y1="33" x2="839.5" y2="33" '
            f'stroke="{accent_col}" stroke-width="1.2" />',
            "  </g>",
            f'  <text x="34" y="21.0" class="t-mono" font-size="11.5">'
            f'<tspan font-size="10" letter-spacing="0.8" fill="{palette.ink_muted}">'
            f"{esc(code)}</tspan>"
            f'<tspan font-size="10.5" font-weight="600" fill="{accent_col}" dx="7">//</tspan>'
            f'<tspan font-size="11.5" font-weight="700" letter-spacing="1.4" '
            f'fill="{palette.ink_primary}" dx="7">{esc(title)}</tspan>'
            "</text>",
            f'  <text x="822" y="20.6" text-anchor="end" class="t-mono" font-size="10" '
            f'letter-spacing="0.7" fill="{palette.ink_muted}">{esc(meta)}</text>',
        ]
    )

    return svg_document(
        spec=spec,
        title=f"{code} // {title} — {meta}",
        desc=desc or f"{code} // {title} ({meta})",
        style_css=style_css,
        defs_body="",
        body=body,
        reduced_motion_rules=reduced_motion_rules,
    )


# ---------------------------------------------------------------------------
# PLATE 3: FOOTER (840 x 56, rx="0")
# ORIGINAL PROTOCOL SHIELD / BRACKET MONOGRAM [◈] — ZERO URAHARA KANJI!
# ---------------------------------------------------------------------------


def render_footer(palette: ThemePalette) -> str:
    spec = CanvasSpec(width=840, height=56)

    style_css = f"""
      @keyframes protocol-seal-outer {{
        0%, 100% {{ opacity: 0.68; }}
        50% {{ opacity: 1; }}
      }}
      @keyframes protocol-seal-core {{
        0%, 100% {{ opacity: 0.72; transform: scale(0.92); }}
        50% {{ opacity: 1; transform: scale(1.08); }}
      }}
      .protocol-seal-outer {{
        animation: protocol-seal-outer {MOTION["pulse"]} {EASE_IN_OUT} infinite;
      }}
      .protocol-seal-core {{
        transform-box: fill-box;
        transform-origin: center;
        animation: protocol-seal-core {MOTION["pulse"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .protocol-seal-outer, .protocol-seal-core {
          opacity: 1 !important;
          transform: none !important;
        }
    """.strip()

    colophon = (
        "NLX64\u00a0\u00a0·\u00a0\u00a0CYBERSEC-SKILLS\u00a0\u00a0·\u00a0\u00a0"
        "AGENTSKILLS.IO OPEN STANDARD\u00a0\u00a0·\u00a0\u00a0MIT"
    )

    outer_diamond = "420.0,10.5 426.5,17.0 420.0,23.5 413.5,17.0"
    inner_diamond = "420.0,14.2 422.8,17.0 420.0,19.8 417.2,17.0"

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
            '  <g aria-label="CyberSec-Skills Protocol Shield Monogram">',
            # Crisp architectural brackets [  ]
            f'    <path d="M 405.5 11.2 L 400.5 11.2 L 400.5 22.8 L 405.5 22.8 '
            f'M 434.5 11.2 L 439.5 11.2 L 439.5 22.8 L 434.5 22.8" '
            f'fill="none" stroke="{palette.line_primary}" stroke-width="0.95" />',
            # Flanking datum dots
            f'    <circle cx="408.2" cy="17.0" r="1.0" fill="{palette.signal_sage}" />',
            f'    <circle cx="431.8" cy="17.0" r="1.0" fill="{palette.signal_sage}" />',
            # Pulsing geometric protocol shield diamond + vermilion core
            f'    <polygon class="protocol-seal-outer" points="{outer_diamond}" fill="none" '
            f'stroke="{palette.signal_sage}" stroke-width="1.05" />',
            f'    <polygon class="protocol-seal-core" points="{inner_diamond}" '
            f'fill="{palette.signal_vermilion}" />',
            "  </g>",
            f'  <text x="420" y="40.5" text-anchor="middle" class="t-mono" '
            f'font-size="9.8" letter-spacing="1.2" '
            f'fill="{palette.ink_muted}">{esc(colophon)}</text>',
        ]
    )

    return svg_document(
        spec=spec,
        title="NLx64 CyberSec-Skills — Protocol Shield Footer",
        desc="Original geometric protocol shield bracket monogram and architectural colophon for CyberSec-Skills.",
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
            f"about-skill-{theme_name}.svg": render_about_skill(palette),
            f"footer-{theme_name}.svg": render_footer(palette),
        }
        for bar in SECTION_BARS:
            outputs[f"{bar.slug}-{theme_name}.svg"] = render_section_bar(
                code=bar.code,
                title=bar.title,
                meta=bar.meta,
                glyph=bar.glyph,
                accent=bar.accent,
                palette=palette,
                desc=bar.desc,
            )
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
