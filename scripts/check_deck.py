#!/usr/bin/env python3
"""Validate a generated single-file HTML presentation for offline purity, WCAG contrast, and slide craft.

Stdlib-only. Exits 0 when there are zero errors (warnings allowed); exits 1 on any error.
"""

from __future__ import annotations

import argparse
import html.parser
import json
import pathlib
import re
import sys

CSS_URL_RE = re.compile(r'url\(\s*(["\']?)([^)"\']+)\1\s*\)', re.IGNORECASE)
STYLE_BLOCK_RE = re.compile(r"<style\b[^>]*>(.*?)</style>", re.IGNORECASE | re.DOTALL)
THEME_BLOCK_RE = re.compile(r'(\[data-theme=(["\'])([^"\']+)\2\]|:root)\s*\{([^}]+)\}', re.DOTALL)
VAR_REF_RE = re.compile(r"^var\(\s*(--[a-z0-9-]+)(?:\s*,\s*([^)]+))?\s*\)$", re.IGNORECASE)
PLACEHOLDER_RE = re.compile(r"\{\{[A-Z0-9_ -]{2,40}\}\}")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
LATIN_WORD_RE = re.compile(r"[A-Za-z0-9_]+")
HEX_COLOR_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
RGB_COLOR_RE = re.compile(r"^rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)")


def _parse_rgb(val: str) -> tuple[float, float, float] | None:
    s = val.strip()
    m_hex = HEX_COLOR_RE.match(s)
    if m_hex:
        h = m_hex.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    m_rgb = RGB_COLOR_RE.match(s)
    if m_rgb:
        return tuple(min(255, int(m_rgb.group(i))) / 255.0 for i in (1, 2, 3))
    return None


def _resolve_token(val: str, props: dict[str, str], depth: int = 0) -> str:
    if depth > 6:
        return val
    s = val.strip()
    m = VAR_REF_RE.match(s)
    if not m:
        return s
    ref_name, fallback = m.group(1), m.group(2)
    if ref_name in props:
        return _resolve_token(props[ref_name], props, depth + 1)
    if fallback:
        return _resolve_token(fallback, props, depth + 1)
    return s


def _rel_luminance(rgb: tuple[float, float, float]) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = map(lin, rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contrast_ratio(c1: str, c2: str) -> float | None:
    rgb1, rgb2 = _parse_rgb(c1), _parse_rgb(c2)
    if rgb1 is None or rgb2 is None:
        return None
    l1, l2 = _rel_luminance(rgb1), _rel_luminance(rgb2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


class _DeckParser(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.slides: list[dict] = []
        self.external_urls: list[str] = []
        self.unlined_locals: list[str] = []
        self.has_notes: bool = False
        self.unclosed_slide: bool = False
        self._slide_depth: int = 0
        self._in_slide: bool = False
        self._cur_slide: dict | None = None
        self._skip_text_depth: int = 0
        self._in_notes: bool = False
        self._notes_depth: int = 0

    def _check_url_ref(self, ref: str, context: str, allow_fragment: bool = False) -> None:
        s = ref.strip()
        if not s or s.lower().startswith("data:"):
            return
        if allow_fragment and s.startswith("#"):
            return
        if s.lower().startswith(("http://", "https://", "//")):
            self.external_urls.append(f"{context}=\"{s}\"")
        else:
            self.unlined_locals.append(f"{context}=\"{s}\"")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        classes = set(attr_map.get("class", "").split())

        # External / un-inlined checks
        if t == "script" and attr_map.get("src"):
            self._check_url_ref(attr_map["src"], "<script src")
        elif t == "link" and attr_map.get("href"):
            self._check_url_ref(attr_map["href"], "<link href")
        elif t == "img" and attr_map.get("src"):
            self._check_url_ref(attr_map["src"], "<img src")
        elif t == "image":
            href = attr_map.get("href") or attr_map.get("xlink:href") or ""
            if href:
                self._check_url_ref(href, "<image href")
        elif t == "use":
            href = attr_map.get("href") or attr_map.get("xlink:href") or ""
            if href:
                self._check_url_ref(href, "<use href", allow_fragment=True)

        # Inline style="...url(...)..." check
        inline_style = attr_map.get("style", "")
        if "url(" in inline_style.lower():
            for m_u in CSS_URL_RE.finditer(inline_style):
                self._check_url_ref(m_u.group(2), f"<{t} style url", allow_fragment=True)

        # Track slide sections
        if t == "section" and "slide" in classes and not self._in_slide:
            self._in_slide = True
            self._slide_depth = 1
            self._cur_slide = {
                "rhythm": attr_map.get("data-rhythm", ""),
                "layout": attr_map.get("data-layout", ""),
                "text_chunks": [],
            }
            self.slides.append(self._cur_slide)
        elif self._in_slide and t == "section":
            self._slide_depth += 1

        if self._in_slide:
            if t == "aside" and "notes" in classes:
                self._in_notes = True
                self._notes_depth = 1
            elif self._in_notes and t == "aside":
                self._notes_depth += 1
            if t in {"pre", "code", "style", "script", "svg"}:
                self._skip_text_depth += 1

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if self._in_slide:
            if t in {"pre", "code", "style", "script", "svg"} and self._skip_text_depth > 0:
                self._skip_text_depth -= 1
            if self._in_notes and t == "aside":
                self._notes_depth -= 1
                if self._notes_depth <= 0:
                    self._in_notes = False
            if t == "section":
                self._slide_depth -= 1
                if self._slide_depth <= 0:
                    self._in_slide = False
                    self._cur_slide = None

    def handle_data(self, data: str) -> None:
        if not self._in_slide or self._cur_slide is None:
            return
        if self._in_notes:
            if data.strip():
                self.has_notes = True
            return
        if self._skip_text_depth == 0:
            self._cur_slide["text_chunks"].append(data)

    def close(self) -> None:
        super().close()
        if self._in_slide:
            self.unclosed_slide = True


def check_deck_file(html_path: pathlib.Path) -> dict:
    html_path = pathlib.Path(html_path)
    text = html_path.read_text(encoding="utf-8")

    errors: list[str] = []
    warnings: list[str] = []

    parser = _DeckParser()
    parser.feed(text)
    parser.close()

    # 1. Slide count & structural closure
    slide_count = len(parser.slides)
    if slide_count == 0:
        errors.append("No <section class=\"slide\"> elements found in HTML.")
    if parser.unclosed_slide:
        errors.append("Unclosed <section class=\"slide\"> tag detected before end of document.")

    # 2. External resource URLs and un-inlined local assets in HTML/SVG tags & inline styles
    for ext_ref in parser.external_urls:
        errors.append(f"External network dependency breaks offline sharing: {ext_ref}")
    for loc_ref in parser.unlined_locals:
        errors.append(f"Un-inlined local asset path (run scripts/inline_assets.py): {loc_ref}")

    # 3. CSS url(...) checks & WCAG AA contrast across themes
    for m_style in STYLE_BLOCK_RE.finditer(text):
        css = m_style.group(1)
        for m_url in CSS_URL_RE.finditer(css):
            ref = m_url.group(2).strip()
            if not ref or ref.lower().startswith("data:") or ref.startswith("#"):
                continue
            if ref.lower().startswith(("http://", "https://", "//")):
                errors.append(f"External CSS URL breaks offline sharing: url(\"{ref}\")")
            else:
                errors.append(f"Un-inlined local CSS asset (run scripts/inline_assets.py): url(\"{ref}\")")

        for m_theme in THEME_BLOCK_RE.finditer(css):
            selector = m_theme.group(1)
            theme_name = m_theme.group(3) or ":root"
            body = m_theme.group(4)
            props = dict(re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;]+);", body))

            bg = _resolve_token(props["--bg"], props) if "--bg" in props else None
            fg = _resolve_token(props["--text"], props) if "--text" in props else None
            if bg and fg:
                cr = _contrast_ratio(bg, fg)
                if cr is not None and cr < 4.5:
                    errors.append(
                        f"WCAG AA contrast failure in {selector} ({theme_name}): "
                        f"--bg {bg} vs --text {fg} = {cr:.2f}:1 (< 4.5:1)"
                    )

            pri = _resolve_token(props["--primary"], props) if "--primary" in props else None
            on_pri = _resolve_token(props["--text-on-primary"], props) if "--text-on-primary" in props else None
            if pri and on_pri:
                cr_pri = _contrast_ratio(pri, on_pri)
                if cr_pri is not None and cr_pri < 4.5:
                    errors.append(
                        f"WCAG AA contrast failure in {selector} ({theme_name}): "
                        f"--primary {pri} vs --text-on-primary {on_pri} = {cr_pri:.2f}:1 (< 4.5:1)"
                    )

            pri_ink = (
                _resolve_token(props["--primary-ink"], props)
                if "--primary-ink" in props
                else pri
            )
            if bg and pri_ink:
                cr_ink = _contrast_ratio(bg, pri_ink)
                if cr_ink is not None and cr_ink < 4.5:
                    errors.append(
                        f"WCAG AA contrast failure in {selector} ({theme_name}): "
                        f"--bg {bg} vs accent ink {pri_ink} = {cr_ink:.2f}:1 (< 4.5:1; set accessible --primary-ink)"
                    )

    # 4. Leftover template placeholders (ignore <script> blocks)
    body_no_script = re.sub(r"<script\b[^>]*>.*?</script>", "", text, flags=re.IGNORECASE | re.DOTALL)
    placeholders = sorted(set(PLACEHOLDER_RE.findall(body_no_script)))
    for ph in placeholders:
        errors.append(f"Unreplaced placeholder token found: {ph}")

    # 5. Rhythm & anti-repetition warnings
    if slide_count >= 6:
        breathing_count = sum(1 for s in parser.slides if s["rhythm"] == "breathing")
        if breathing_count == 0:
            warnings.append(
                f"Deck has {slide_count} slides with 0 breathing slides; add at least 1 data-rhythm=\"breathing\" slide for visual pace."
            )

    run_layout = ""
    run_len = 0
    for idx, s in enumerate(parser.slides, start=1):
        lay = s["layout"]
        if lay and lay == run_layout:
            run_len += 1
            if run_len == 3:
                warnings.append(
                    f"Layout repetition: slides P{idx-2:02d}–P{idx:02d} all use data-layout=\"{lay}\"; vary composition."
                )
        else:
            run_layout = lay
            run_len = 1

        plain = " ".join(s["text_chunks"])
        cjk_n = len(CJK_RE.findall(plain))
        latin_n = len(LATIN_WORD_RE.findall(plain))
        if cjk_n > 280 or latin_n > 220:
            warnings.append(
                f"Slide P{idx:02d} ({lay or 'unknown'}) has high text density ({cjk_n} CJK chars, {latin_n} Latin tokens); check for 1280x720 overflow."
            )

    # 6. File size warning
    size_mb = html_path.stat().st_size / (1024 * 1024)
    if size_mb > 5.0:
        warnings.append(f"Deck file size is {size_mb:.2f} MB (> 5.0 MB); check embedded image compression.")

    return {
        "errors": errors,
        "warnings": warnings,
        "slide_count": slide_count,
        "has_notes": parser.has_notes,
        "size_bytes": html_path.stat().st_size,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Validate a generated dy-html-slides HTML presentation.")
    ap.add_argument("html_file", type=pathlib.Path, help="Path to generated .html deck")
    ap.add_argument("--json", action="store_true", help="Output JSON report")
    args = ap.parse_args(argv)

    if not args.html_file.is_file():
        print(f"ERROR: File not found: {args.html_file}", file=sys.stderr)
        return 1

    res = check_deck_file(args.html_file)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if not res["errors"] else "FAIL"
        mb = res["size_bytes"] / (1024 * 1024)
        notes_tag = "notes=opt-in(present)" if res["has_notes"] else "notes=none(customer-clean)"
        print(f"{status}: {res['slide_count']} slides, {mb:.2f} MB, {notes_tag}, {len(res['errors'])} errors, {len(res['warnings'])} warnings")
        for e in res["errors"]:
            print(f"  ERROR: {e}")
        for w in res["warnings"]:
            print(f"  WARN:  {w}")
    return 0 if not res["errors"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
