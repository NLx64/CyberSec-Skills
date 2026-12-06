#!/usr/bin/env python3
"""Stdlib-only static verification gate for NLx64/CyberSec-Skills assets and README.

Enforces:
- Valid XML and exact canvas dimensions / viewBox for all generated SVGs
- File size < 55 KB per SVG
- Sharp outer architectural plates (rx=0, ry=0)
- Mobile typography floor (font-size >= 9.5)
- prefers-reduced-motion: reduce support
- Infinite CSS animation durations >= 6.0s
- transform-box: fill-box and transform-origin for transform @keyframes
- Zero <script>, <foreignObject>, inline event handlers, javascript: URIs, or external URLs
- Zero shields.io, capsule-render, demolab.com, vercel.app, or external GIFs in README.md
- Complete dual-theme <picture> parity and zero broken relative/anchor links in README.md
"""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
README_PATH = REPO_ROOT / "README.md"

MAX_SVG_BYTES = 55_000
MAX_SECTION_BAR_BYTES = 5_000
MIN_INFINITE_DURATION_SECONDS = 6.0
MIN_FONT_SIZE = 9.5

EXPECTED_SPECS: dict[str, tuple[int, int]] = {
    "hero": (840, 384),
    "about-skill": (840, 340),
    "sec-about": (840, 34),
    "sec-skills": (840, 34),
    "sec-quickstart": (840, 34),
    "sec-guardrails": (840, 34),
    "footer": (840, 56),
    "nav-catalog": (174, 30),
    "nav-quickstart": (174, 30),
    "nav-blog": (174, 30),
    "nav-standard": (174, 30),
    "nav-profile": (174, 30),
    "nav-lab": (174, 30),
    "nav-cskb": (174, 30),
    "nav-linkedin": (174, 30),
}

REQUIRED_HTML_ANCHORS: tuple[str, ...] = (
    "available-skills",
    "quick-start",
)

ALLOWED_XMLNS_RE = re.compile(
    r"""xmlns(?::[a-zA-Z0-9_-]+)?\s*=\s*["']http://www\.w3\.org/(?:2000/svg|1999/xlink)["']""",
    re.IGNORECASE,
)
URL_SCHEME_RE = re.compile(r"https?://", re.IGNORECASE)
EVENT_ATTR_RE = re.compile(r"^on[a-z]+$", re.IGNORECASE)
RAW_EVENT_ATTR_RE = re.compile(r"\bon[a-z]+\s*=", re.IGNORECASE)
REDUCED_MOTION_RE = re.compile(
    r"@media\s*\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)\s*\{",
    re.IGNORECASE,
)
TIME_TOKEN_RE = re.compile(r"\b(\d+(?:\.\d+)?)(m?s)\b", re.IGNORECASE)
KEYFRAMES_HEAD_RE = re.compile(r"@keyframes\s+[a-zA-Z0-9_-]+\s*\{", re.IGNORECASE)

BANNED_README_TOKENS: tuple[str, ...] = (
    "shields.io",
    "capsule-render",
    "demolab.com",
    "vercel.app",
    "komarev.com",
    "user-images.githubusercontent.com",
)
EXTERNAL_GIF_RE = re.compile(r"https?://[^\s\"'<>)]+\.gif(?:\?[^\s\"'<>)]*)?", re.IGNORECASE)
PICTURE_BLOCK_RE = re.compile(r"<picture\b[^>]*>.*?</picture>", re.DOTALL | re.IGNORECASE)
DARK_MEDIA_RE = re.compile(r"prefers-color-scheme\s*:\s*dark", re.IGNORECASE)
LIGHT_MEDIA_RE = re.compile(r"prefers-color-scheme\s*:\s*light", re.IGNORECASE)
ASSET_MODULE_RE = re.compile(r"^\./assets/([a-z0-9_-]+)-(dark|light)\.svg$")
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")
HTML_HREF_RE = re.compile(r"""<a\b[^>]*\bhref\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
HTML_ANCHOR_ID_RE = re.compile(
    r"""<a\b[^>]*\bid\s*=\s*["']([^"']+)["'][^>]*>\s*</a>""", re.IGNORECASE
)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)


class _PictureParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.sources: list[dict[str, str]] = []
        self.imgs: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        if t == "source":
            self.sources.append(attr_map)
        elif t == "img":
            self.imgs.append(attr_map)


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[1] if "}" in tag else tag


def _extract_brace_block(css: str, open_brace_idx: int) -> str:
    depth = 0
    for idx in range(open_brace_idx, len(css)):
        ch = css[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return css[open_brace_idx + 1 : idx]
    return css[open_brace_idx + 1 :]


def _split_top_level_commas(value: str) -> list[str]:
    parts: list[str] = []
    depth = 0
    start = 0
    for idx, ch in enumerate(value):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == "," and depth == 0:
            parts.append(value[start:idx].strip())
            start = idx + 1
    parts.append(value[start:].strip())
    return [p for p in parts if p]


def _parse_seconds(match: re.Match[str]) -> float:
    amount = float(match.group(1))
    return amount / 1000.0 if match.group(2).lower() == "ms" else amount


def _parse_svg_length(raw: str | None) -> float | None:
    if raw is None:
        return None
    cleaned = raw.strip()
    if cleaned.endswith("px"):
        cleaned = cleaned[:-2].strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def _github_heading_slug(text: str) -> str:
    cleaned = re.sub(r"`([^`]*)`", r"\1", text)
    cleaned = re.sub(r"<[^>]+>", "", cleaned)
    cleaned = cleaned.strip().lower()
    cleaned = re.sub(r"[^\w\s-]", "", cleaned)
    cleaned = re.sub(r"\s+", "-", cleaned)
    return cleaned


def _check_infinite_durations(css: str, rel: str) -> list[str]:
    violations: list[str] = []

    for anim_match in re.finditer(r"\banimation\s*:\s*([^;{}]+)", css, re.IGNORECASE):
        decl = anim_match.group(1)
        for item in _split_top_level_commas(decl):
            if not re.search(r"\binfinite\b", item, re.IGNORECASE):
                continue
            time_match = TIME_TOKEN_RE.search(item)
            if not time_match:
                violations.append(f"{rel}: infinite animation missing duration: '{item}'")
                continue
            seconds = _parse_seconds(time_match)
            if seconds < MIN_INFINITE_DURATION_SECONDS:
                violations.append(
                    f"{rel}: infinite animation duration {seconds}s < "
                    f"{MIN_INFINITE_DURATION_SECONDS}s ('{item}')"
                )

    for block_match in re.finditer(r"\{([^{}]*)\}", css):
        body = block_match.group(1)
        if not re.search(
            r"animation-iteration-count\s*:\s*[^;]*\binfinite\b", body, re.IGNORECASE
        ):
            continue
        dur_match = re.search(r"animation-duration\s*:\s*([^;]+)", body, re.IGNORECASE)
        if not dur_match:
            violations.append(
                f"{rel}: animation-iteration-count: infinite without animation-duration"
            )
            continue
        for item in _split_top_level_commas(dur_match.group(1)):
            time_match = TIME_TOKEN_RE.search(item)
            if not time_match:
                violations.append(f"{rel}: invalid infinite animation-duration: '{item}'")
                continue
            seconds = _parse_seconds(time_match)
            if seconds < MIN_INFINITE_DURATION_SECONDS:
                violations.append(
                    f"{rel}: infinite animation-duration {seconds}s < "
                    f"{MIN_INFINITE_DURATION_SECONDS}s"
                )

    return violations


def _check_single_svg(mod: str, theme: str) -> list[str]:
    violations: list[str] = []
    svg_path = ASSETS_DIR / f"{mod}-{theme}.svg"
    rel = svg_path.relative_to(REPO_ROOT).as_posix()

    if not svg_path.exists():
        return [f"{rel}: expected SVG asset does not exist"]

    raw_bytes = svg_path.read_bytes()
    size_limit = MAX_SECTION_BAR_BYTES if mod.startswith("sec-") else MAX_SVG_BYTES
    if len(raw_bytes) >= size_limit:
        violations.append(
            f"{rel}: file size {len(raw_bytes)} bytes exceeds limit ({size_limit} bytes)"
        )

    content = raw_bytes.decode("utf-8", errors="replace")
    try:
        root = ET.fromstring(content)
    except ET.ParseError as exc:
        return [*violations, f"{rel}: invalid XML: {exc}"]

    exp_w, exp_h = EXPECTED_SPECS[mod]
    exp_vb = f"0 0 {exp_w} {exp_h}"
    if root.attrib.get("width") != str(exp_w):
        violations.append(f"{rel}: width='{root.attrib.get('width')}', expected '{exp_w}'")
    if root.attrib.get("height") != str(exp_h):
        violations.append(f"{rel}: height='{root.attrib.get('height')}', expected '{exp_h}'")
    if root.attrib.get("viewBox") != exp_vb:
        violations.append(f"{rel}: viewBox='{root.attrib.get('viewBox')}', expected '{exp_vb}'")

    outer_plate_threshold = float(exp_w - 2)
    for elem in root.iter():
        local = _local_name(elem.tag).lower()
        if local == "script":
            violations.append(f"{rel}: banned <script> element detected")
        if local == "foreignobject":
            violations.append(f"{rel}: banned <foreignObject> element detected")
        for attr in elem.attrib:
            if EVENT_ATTR_RE.match(_local_name(attr)):
                violations.append(f"{rel}: banned event handler attribute '{attr}'")

        # Enforce sharp outer architectural plates (rx=0, ry=0)
        if local == "rect":
            raw_w = (elem.attrib.get("width") or "").strip()
            w_val = _parse_svg_length(raw_w)
            is_outer = raw_w == "100%" or (w_val is not None and w_val >= outer_plate_threshold)
            if is_outer:
                for corner_attr in ("rx", "ry"):
                    c_val = _parse_svg_length(elem.attrib.get(corner_attr))
                    if c_val is not None and c_val > 0:
                        violations.append(
                            f"{rel}: outer plate <rect width='{raw_w}' "
                            f"{corner_attr}='{elem.attrib.get(corner_attr)}'> must have rx=0, ry=0"
                        )

        # Enforce typography readability floor (font-size >= 9.5)
        if local in ("text", "tspan") and "font-size" in elem.attrib:
            raw_fs = elem.attrib.get("font-size")
            fs_val = _parse_svg_length(raw_fs)
            if fs_val is not None and fs_val < MIN_FONT_SIZE:
                snippet = "".join(elem.itertext()).strip().replace("\n", " ")[:40]
                violations.append(
                    f"{rel}: <{local}> ({snippet!r}) font-size={fs_val:g} < {MIN_FONT_SIZE}"
                )

    if RAW_EVENT_ATTR_RE.search(content):
        if not any("event handler attribute" in v for v in violations):
            violations.append(f"{rel}: banned inline event handler pattern detected")
    if "javascript:" in content.lower():
        violations.append(f"{rel}: banned 'javascript:' URI detected")
    if "紅姫" in content or "benihime" in content.lower():
        violations.append(
            f"{rel}: Urahara profile kanji '紅姫'/Benihime must not appear in CyberSec-Skills"
        )

    sanitized_ns = ALLOWED_XMLNS_RE.sub("", content)
    if URL_SCHEME_RE.search(sanitized_ns):
        violations.append(f"{rel}: external http:// or https:// URL detected inside SVG")

    css = "\n".join(
        elem.text for elem in root.iter() if _local_name(elem.tag).lower() == "style" and elem.text
    )

    rm_match = REDUCED_MOTION_RE.search(css)
    if not rm_match:
        violations.append(f"{rel}: missing @media (prefers-reduced-motion: reduce)")
    else:
        rm_body = _extract_brace_block(css, rm_match.end() - 1)
        if not re.search(r"animation\s*:\s*none", rm_body, re.IGNORECASE):
            violations.append(f"{rel}: prefers-reduced-motion block missing 'animation: none'")

    violations.extend(_check_infinite_durations(css, rel))

    has_transform_kf = False
    for kf_match in KEYFRAMES_HEAD_RE.finditer(css):
        kf_body = _extract_brace_block(css, kf_match.end() - 1)
        if re.search(r"\btransform\s*:", kf_body, re.IGNORECASE):
            has_transform_kf = True
            break

    if has_transform_kf:
        if not re.search(r"transform-box\s*:\s*fill-box", css, re.IGNORECASE):
            violations.append(f"{rel}: transform @keyframes requires 'transform-box: fill-box'")
        if not re.search(r"transform-origin\s*:", css, re.IGNORECASE):
            violations.append(f"{rel}: transform @keyframes requires 'transform-origin:'")

    return violations


def check_svgs() -> list[str]:
    violations: list[str] = []
    expected_files = {
        f"{mod}-{theme}.svg" for mod in EXPECTED_SPECS for theme in ("dark", "light")
    }

    for mod in EXPECTED_SPECS:
        for theme in ("dark", "light"):
            violations.extend(_check_single_svg(mod, theme))

    if ASSETS_DIR.exists():
        for svg_file in sorted(ASSETS_DIR.rglob("*.svg")):
            rel_to_assets = svg_file.relative_to(ASSETS_DIR).as_posix()
            if rel_to_assets not in expected_files:
                violations.append(
                    f"{svg_file.relative_to(REPO_ROOT).as_posix()}: unexpected SVG asset"
                )
    return violations


def _check_relative_link(target: str, anchors: set[str], context: str) -> str | None:
    cleaned = target.strip()
    if not cleaned:
        return f"README.md ({context}): empty link target"
    if cleaned.startswith(("https://", "http://", "mailto:")):
        return None
    if cleaned.startswith("#"):
        slug = cleaned[1:]
        if slug not in anchors:
            return f"README.md ({context}): broken anchor link '{cleaned}'"
        return None

    path_part = cleaned.split("#", 1)[0].split("?", 1)[0]
    resolved = (REPO_ROOT / path_part).resolve()
    try:
        resolved.relative_to(REPO_ROOT.resolve())
    except ValueError:
        return f"README.md ({context}): relative link escapes repository root: '{cleaned}'"
    if not resolved.exists():
        return f"README.md ({context}): broken relative link '{cleaned}'"
    return None


def check_readme() -> list[str]:
    if not README_PATH.exists():
        return ["README.md: file does not exist"]

    content = README_PATH.read_text(encoding="utf-8")
    lower = content.lower()
    violations: list[str] = []

    for token in BANNED_README_TOKENS:
        if token in lower:
            violations.append(f"README.md: banned external widget/badge token '{token}' detected")

    if EXTERNAL_GIF_RE.search(content):
        violations.append("README.md: external GIF reference detected")
    if "紅姫" in content or "benihime" in lower:
        violations.append("README.md: Urahara kanji '紅姫'/Benihime must not appear in CyberSec-Skills")

    picture_blocks = PICTURE_BLOCK_RE.findall(content)
    if not picture_blocks:
        violations.append("README.md: no <picture> elements found")

    seen_modules: set[str] = set()
    for idx, block in enumerate(picture_blocks, start=1):
        parser = _PictureParser()
        parser.feed(block)
        ctx = f"<picture> #{idx}"

        dark_sources = [s for s in parser.sources if DARK_MEDIA_RE.search(s.get("media", ""))]
        light_sources = [s for s in parser.sources if LIGHT_MEDIA_RE.search(s.get("media", ""))]

        if not dark_sources:
            violations.append(f"README.md ({ctx}): missing prefers-color-scheme: dark <source>")
        if not light_sources:
            violations.append(f"README.md ({ctx}): missing prefers-color-scheme: light <source>")

        detected_mod: str | None = None
        for src_tag in dark_sources:
            srcset = src_tag.get("srcset", "").strip()
            m = ASSET_MODULE_RE.match(srcset)
            if not m or m.group(2) != "dark":
                violations.append(f"README.md ({ctx}): invalid dark srcset '{srcset}'")
            else:
                detected_mod = detected_mod or m.group(1)
                if not (REPO_ROOT / srcset.removeprefix("./")).exists():
                    violations.append(f"README.md ({ctx}): missing asset '{srcset}'")

        for src_tag in light_sources:
            srcset = src_tag.get("srcset", "").strip()
            m = ASSET_MODULE_RE.match(srcset)
            if not m or m.group(2) != "light":
                violations.append(f"README.md ({ctx}): invalid light srcset '{srcset}'")
            else:
                detected_mod = detected_mod or m.group(1)
                if not (REPO_ROOT / srcset.removeprefix("./")).exists():
                    violations.append(f"README.md ({ctx}): missing asset '{srcset}'")

        if len(parser.imgs) != 1:
            violations.append(f"README.md ({ctx}): expected 1 <img>, found {len(parser.imgs)}")
            continue

        img = parser.imgs[0]
        img_src = img.get("src", "").strip()
        m_img = ASSET_MODULE_RE.match(img_src)
        if not m_img:
            violations.append(f"README.md ({ctx}): invalid <img> src '{img_src}'")
        elif not (REPO_ROOT / img_src.removeprefix("./")).exists():
            violations.append(f"README.md ({ctx}): missing <img> asset '{img_src}'")

        mod = detected_mod or (m_img.group(1) if m_img else None)
        if not img.get("alt", "").strip():
            violations.append(f"README.md ({ctx}): <img> missing alt attribute")

        raw_w = img.get("width", "").strip()
        raw_h = img.get("height", "").strip()
        if not raw_w.isdigit() or not raw_h.isdigit():
            violations.append(f"README.md ({ctx}): <img> requires integer width & height")
        elif mod and mod in EXPECTED_SPECS:
            exp_w, exp_h = EXPECTED_SPECS[mod]
            if int(raw_w) != exp_w or int(raw_h) != exp_h:
                violations.append(
                    f"README.md ({ctx}): <img> {raw_w}x{raw_h} != expected {exp_w}x{exp_h} for '{mod}'"
                )

        if mod and mod in EXPECTED_SPECS:
            seen_modules.add(mod)

    for mod in EXPECTED_SPECS:
        if mod not in seen_modules:
            violations.append(f"README.md: missing required <picture> module '{mod}'")

    # Strip fenced code blocks before checking links & headings
    prose = FENCED_CODE_RE.sub("", content)

    anchors: set[str] = set()
    slug_counts: dict[str, int] = {}
    for h_match in HEADING_RE.finditer(prose):
        violations.append(
            f"README.md: plain Markdown heading '{h_match.group(0)}' should be replaced by architectural SVG bar or <details>"
        )
        base = _github_heading_slug(h_match.group(2))
        if not base:
            continue
        count = slug_counts.get(base, 0)
        slug_counts[base] = count + 1
        anchors.add(base if count == 0 else f"{base}-{count}")

    html_anchors: set[str] = set()
    for a_match in HTML_ANCHOR_ID_RE.finditer(prose):
        anchor_id = a_match.group(1).strip()
        if anchor_id:
            html_anchors.add(anchor_id)
            anchors.add(anchor_id)

    for req_anchor in REQUIRED_HTML_ANCHORS:
        if req_anchor not in html_anchors:
            violations.append(
                f"README.md: missing required anchor '<a id=\"{req_anchor}\"></a>' for nav tile fragment link"
            )

    for m_link in MD_LINK_RE.finditer(prose):
        label = m_link.group(1).strip()
        target = m_link.group(2).strip()
        if not label:
            violations.append(f"README.md: Markdown link to '{target}' has empty label")
        err = _check_relative_link(target, anchors, f"md link [{label}]")
        if err:
            violations.append(err)

    for h_link in HTML_HREF_RE.finditer(prose):
        target = h_link.group(1).strip()
        err = _check_relative_link(target, anchors, "html <a href>")
        if err:
            violations.append(err)

    return violations


def main() -> int:
    violations = [*check_svgs(), *check_readme()]
    if violations:
        print(f"FAILED: {len(violations)} static check violation(s):", file=sys.stderr)
        for v in violations:
            print(f"  - {v}", file=sys.stderr)
        return 1

    print(
        f"PASSED: All {len(EXPECTED_SPECS) * 2} dual-theme SVG assets and README.md "
        "passed every static, accessibility, motion, security, and link check."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
