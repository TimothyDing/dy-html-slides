#!/usr/bin/env python3
"""Inline local image assets (brand KVs, logos, screenshots) into a single HTML deck.

Stdlib-only. Converts local <img src>, SVG <image href/xlink:href>, inline style="...url(...)...",
and <style> CSS url(...) references to base64 data URIs in-place. Deduplicates repeated CSS url(...)
assets via idempotent :root custom properties so multi-slide logos/backgrounds are stored once.
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import pathlib
import re
import sys
import urllib.parse

MIME_OVERRIDES = {
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
}

SKIP_PREFIXES = ("data:", "http://", "https://", "mailto:", "#", "javascript:")

CSS_URL_RE = re.compile(r'url\(\s*(["\']?)([^)"\']+)\1\s*\)', re.IGNORECASE)
IMG_SRC_RE = re.compile(r'(<img\b[^>]*?\bsrc\s*=\s*)(["\'])([^"\']+)\2', re.IGNORECASE)
SVG_IMG_HREF_RE = re.compile(r'(<image\b[^>]*?\b(?:xlink:)?href\s*=\s*)(["\'])([^"\']+)\2', re.IGNORECASE)
INLINE_STYLE_ATTR_RE = re.compile(
    r'(\bstyle\s*=\s*)(?:"([^"]*?url\([^"]*?)"|\'([^\']*?url\([^\']*?)\')',
    re.IGNORECASE,
)
STYLE_BLOCK_RE = re.compile(r"(<style\b[^>]*>)(.*?)(</style>)", re.IGNORECASE | re.DOTALL)
EXISTING_VAR_RE = re.compile(r"--_inlined_asset_(\d+)\b")


def _should_skip(ref: str) -> bool:
    s = ref.strip()
    return (not s) or s.lower().startswith(SKIP_PREFIXES) or s.startswith("var(")


def _resolve_asset(ref: str, search_roots: list[pathlib.Path]) -> pathlib.Path:
    raw = ref.strip()
    unquoted = urllib.parse.unquote(raw)
    candidates = [raw] if raw == unquoted else [unquoted, raw]

    for cand in candidates:
        p = pathlib.Path(cand)
        if p.is_absolute() and p.is_file():
            return p.resolve()
        for base in search_roots:
            probe = (base / cand).resolve()
            if probe.is_file():
                return probe
            if cand.startswith("assets/") and base.name == "assets":
                probe2 = (base / cand[len("assets/"):]).resolve()
                if probe2.is_file():
                    return probe2

    raise FileNotFoundError(
        f"Local asset not found: '{ref}' (searched: {', '.join(str(r) for r in search_roots)})"
    )


def _encode_data_uri(file_path: pathlib.Path) -> str:
    ext = file_path.suffix.lower()
    mime = MIME_OVERRIDES.get(ext) or mimetypes.guess_type(str(file_path))[0] or "application/octet-stream"
    b64 = base64.b64encode(file_path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def inline_html_assets(
    html_path: pathlib.Path,
    asset_root: pathlib.Path | None = None,
    max_mb: float = 5.0,
) -> dict:
    html_path = pathlib.Path(html_path).resolve()
    skill_dir = pathlib.Path(__file__).resolve().parent.parent

    search_roots: list[pathlib.Path] = [html_path.parent]
    if asset_root is not None:
        ar = pathlib.Path(asset_root).resolve()
        search_roots.append(ar)
        if ar.name == "assets":
            search_roots.append(ar.parent)
    search_roots.append(skill_dir)
    search_roots.append(skill_dir / "assets")

    text = html_path.read_text(encoding="utf-8")
    cache: dict[pathlib.Path, str] = {}
    css_var_names: dict[pathlib.Path, str] = {}
    css_usage_counts: dict[pathlib.Path, int] = {}
    inlined_count = 0

    def get_uri(resolved: pathlib.Path) -> str:
        if resolved not in cache:
            cache[resolved] = _encode_data_uri(resolved)
        return cache[resolved]

    # Determine next safe variable index so re-runs never collide with prior hoisted vars
    existing_nums = [int(n) for n in EXISTING_VAR_RE.findall(text)]
    next_idx = (max(existing_nums) + 1) if existing_nums else 0

    # Pass 1: count CSS url(...) references per resolved file for deduplication
    for m_style in STYLE_BLOCK_RE.finditer(text):
        css_body = m_style.group(2)
        for m_url in CSS_URL_RE.finditer(css_body):
            ref = m_url.group(2)
            if _should_skip(ref):
                continue
            resolved = _resolve_asset(ref, search_roots)
            css_usage_counts[resolved] = css_usage_counts.get(resolved, 0) + 1

    hoisted_defs: list[str] = []
    for resolved, count in css_usage_counts.items():
        if count >= 2:
            vname = f"--_inlined_asset_{next_idx}"
            next_idx += 1
            css_var_names[resolved] = vname
            hoisted_defs.append(f'  {vname}: url("{get_uri(resolved)}");')

    # Pass 2: rewrite <style> blocks
    first_style_done = False

    def replace_style(m_style: re.Match) -> str:
        nonlocal inlined_count, first_style_done
        open_tag, body, close_tag = m_style.group(1), m_style.group(2), m_style.group(3)

        def repl_url(m_url: re.Match) -> str:
            nonlocal inlined_count
            ref = m_url.group(2)
            if _should_skip(ref):
                return m_url.group(0)
            resolved = _resolve_asset(ref, search_roots)
            inlined_count += 1
            if resolved in css_var_names:
                return f"var({css_var_names[resolved]})"
            return f'url("{get_uri(resolved)}")'

        new_body = CSS_URL_RE.sub(repl_url, body)
        if hoisted_defs and not first_style_done:
            hoist_block = "\n/* Deduplicated inlined assets */\n:root {\n" + "\n".join(hoisted_defs) + "\n}\n"
            new_body = hoist_block + new_body
            first_style_done = True
        return f"{open_tag}{new_body}{close_tag}"

    text = STYLE_BLOCK_RE.sub(replace_style, text)

    # Pass 3: rewrite <img src="..."> and SVG <image href="...">
    def replace_attr_ref(m: re.Match) -> str:
        nonlocal inlined_count
        prefix, quote, ref = m.group(1), m.group(2), m.group(3)
        if _should_skip(ref):
            return m.group(0)
        resolved = _resolve_asset(ref, search_roots)
        inlined_count += 1
        return f"{prefix}{quote}{get_uri(resolved)}{quote}"

    text = IMG_SRC_RE.sub(replace_attr_ref, text)
    text = SVG_IMG_HREF_RE.sub(replace_attr_ref, text)

    # Pass 4: rewrite inline style="...url(...)..."
    def replace_inline_style(m_attr: re.Match) -> str:
        nonlocal inlined_count
        prefix = m_attr.group(1)
        if m_attr.group(2) is not None:
            outer_quote, inner_quote, style_val = '"', "'", m_attr.group(2)
        else:
            outer_quote, inner_quote, style_val = "'", '"', m_attr.group(3)

        def repl_inline_url(m_u: re.Match) -> str:
            nonlocal inlined_count
            ref = m_u.group(2)
            if _should_skip(ref):
                return m_u.group(0)
            resolved = _resolve_asset(ref, search_roots)
            inlined_count += 1
            return f"url({inner_quote}{get_uri(resolved)}{inner_quote})"

        new_style = CSS_URL_RE.sub(repl_inline_url, style_val)
        return f"{prefix}{outer_quote}{new_style}{outer_quote}"

    text = INLINE_STYLE_ATTR_RE.sub(replace_inline_style, text)

    html_path.write_text(text, encoding="utf-8")
    out_bytes = html_path.stat().st_size
    warnings: list[str] = []
    size_mb = out_bytes / (1024 * 1024)
    if size_mb > max_mb:
        warnings.append(
            f"Output HTML size is {size_mb:.2f} MB (exceeds {max_mb:.2f} MB threshold); "
            "consider compressing large PNG/JPEG screenshots if sharing over chat."
        )

    return {
        "inlined_count": inlined_count,
        "unique_assets": len(cache),
        "deduped_css_assets": len(css_var_names),
        "output_bytes": out_bytes,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Base64-inline local assets into a single HTML slide deck.")
    parser.add_argument("html_file", type=pathlib.Path, help="Path to generated .html deck")
    parser.add_argument("--asset-root", type=pathlib.Path, default=None, help="Optional extra root directory for relative assets")
    parser.add_argument("--max-mb", type=float, default=5.0, help="Warn if output exceeds this size in MB (default: 5.0)")
    parser.add_argument("--json", action="store_true", help="Print JSON summary")
    args = parser.parse_args(argv)

    try:
        res = inline_html_assets(args.html_file, asset_root=args.asset_root, max_mb=args.max_mb)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        mb = res["output_bytes"] / (1024 * 1024)
        print(
            f"OK: inlined {res['inlined_count']} references "
            f"({res['unique_assets']} unique files, {res['deduped_css_assets']} CSS-deduplicated) -> {mb:.2f} MB"
        )
        for w in res["warnings"]:
            print(f"WARNING: {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
