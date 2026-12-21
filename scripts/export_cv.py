#!/usr/bin/env python3
"""Convert a tailored Markdown CV into a single-column, ATS-safe HTML file.

The HTML uses only system fonts and print CSS. Open it in any browser and
use Print → Save as PDF. No network, no weasyprint, no pandoc required.

Examples:
  python3 scripts/export_cv.py templates/himalayas-cv.md -o /tmp/cv.html
  python3 scripts/export_cv.py workspace/cv.md
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
CODE_RE = re.compile(r"`([^`]+)`")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
ITALIC_RE = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")


def format_plain(text: str) -> str:
    """Escape a slice of text, then restore code, bold, and italic."""
    escaped = html.escape(text)
    escaped = CODE_RE.sub(r"<code>\1</code>", escaped)
    escaped = BOLD_RE.sub(r"<strong>\1</strong>", escaped)
    escaped = ITALIC_RE.sub(r"<em>\1</em>", escaped)
    return escaped


def inline(text: str) -> str:
    """Render a small inline Markdown subset without letting raw HTML through."""
    pieces: list[str] = []
    cursor = 0
    for match in LINK_RE.finditer(text):
        pieces.append(format_plain(text[cursor:match.start()]))
        label = format_plain(match.group(1))
        url = html.escape(match.group(2), quote=True)
        pieces.append(f'<a href="{url}">{label}</a>')
        cursor = match.end()
    pieces.append(format_plain(text[cursor:]))
    return "".join(pieces).strip()


def title_from(lines: list[str], fallback: str) -> str:
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip() or fallback
    return fallback


def to_html(markdown: str, title: str) -> str:
    lines = markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    if title == "":
        title = title_from(lines, "CV")

    blocks: list[str] = []
    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        if stripped in {"---", "***", "___"}:
            blocks.append("<hr>")
            index += 1
            continue

        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            level = min(max(level, 1), 3)
            content = stripped[level:].strip()
            blocks.append(f"<h{level}>{inline(content)}</h{level}>")
            index += 1
            continue

        if stripped.startswith(("- ", "* ")):
            items = []
            while index < len(lines) and lines[index].strip().startswith(("- ", "* ")):
                items.append(f"<li>{inline(lines[index].strip()[2:])}</li>")
                index += 1
            blocks.append("<ul>\n" + "\n".join(items) + "\n</ul>")
            continue

        if re.match(r"\d+\.\s+", stripped):
            items = []
            while index < len(lines) and re.match(r"\d+\.\s+", lines[index].strip()):
                item = re.sub(r"^\d+\.\s+", "", lines[index].strip())
                items.append(f"<li>{inline(item)}</li>")
                index += 1
            blocks.append("<ol>\n" + "\n".join(items) + "\n</ol>")
            continue

        paragraph = [stripped]
        index += 1
        while index < len(lines):
            nxt = lines[index].strip()
            if (
                not nxt
                or nxt.startswith("#")
                or nxt.startswith(("- ", "* "))
                or nxt in {"---", "***", "___"}
                or re.match(r"\d+\.\s+", nxt)
            ):
                break
            paragraph.append(nxt)
            index += 1
        blocks.append(f"<p>{inline(' '.join(paragraph))}</p>")

    body = "\n".join(blocks)
    safe_title = html.escape(title)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{safe_title}</title>
<style>
  @page {{ size: A4; margin: 14mm 16mm; }}
  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; padding: 0; background: #fff; color: #111; }}
  body {{
    font-family: "Liberation Sans", "Nimbus Sans", Arial, Helvetica, sans-serif;
    font-size: 11pt;
    line-height: 1.38;
    max-width: 720px;
    margin: 24px auto;
    padding: 0 20px 32px;
  }}
  h1 {{ font-size: 20pt; line-height: 1.15; margin: 0 0 4px; font-weight: 700; }}
  h2 {{
    font-size: 11.5pt;
    margin: 16px 0 6px;
    padding-bottom: 2px;
    border-bottom: 1px solid #222;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    font-weight: 700;
  }}
  h3 {{ font-size: 11.5pt; margin: 10px 0 2px; font-weight: 700; }}
  p {{ margin: 0 0 8px; }}
  ul, ol {{ margin: 2px 0 8px; padding-left: 1.15em; }}
  li {{ margin: 2px 0; }}
  a {{ color: inherit; text-decoration: none; }}
  code {{ font-family: "Liberation Mono", "Courier New", monospace; font-size: 0.95em; }}
  hr {{ border: 0; border-top: 1px solid #ccc; margin: 10px 0; }}
  .print-hint {{
    margin-top: 28px;
    font-size: 9pt;
    color: #555;
  }}
  @media print {{
    body {{ margin: 0; padding: 0; max-width: none; }}
    .print-hint {{ display: none; }}
    a {{ text-decoration: none; }}
    h2 {{ break-after: avoid; }}
    h3, li {{ break-inside: avoid; }}
  }}
</style>
</head>
<body>
{body}
<p class="print-hint">Print-to-PDF: open this file in any browser, choose Print, set margins to Default, and turn off browser headers and footers. Single column, system fonts, no images.</p>
</body>
</html>
"""


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="export_cv.py",
        description="Convert a Markdown CV into standalone ATS-safe HTML for Print-to-PDF.",
    )
    parser.add_argument("cv", type=Path, help="Markdown CV file")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="HTML output path (default: same name as the CV, with .html)",
    )
    parser.add_argument("--title", default="", help="Document title (default: first H1)")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if not args.cv.is_file():
        print(f"error: CV not found: {args.cv}", file=sys.stderr)
        return 1
    markdown = args.cv.read_text(encoding="utf-8")
    output = args.output or args.cv.with_suffix(".html")
    document = to_html(markdown, args.title)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(document, encoding="utf-8")
    print(f"Wrote {output} ({len(document)} bytes)")
    print("Open it in a browser and Print → Save as PDF. No external assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
