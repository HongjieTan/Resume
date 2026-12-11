#!/usr/bin/env python3
"""Turn a Markdown Preview Enhanced (light) HTML export into a dark, print-ready HTML.

Why this exists:
    resume-dark.css used to flip the icon colour with `filter: invert(1)`. Firefox
    rasterises any filtered element at its *layout* size (16px), then the print
    engine scales that bitmap up to paper resolution, so every 16px icon turns
    into a blocky mess at 300dpi. Recolouring the SVG source keeps it vector.

What it does:
    1. every inlined `data:image/svg+xml;...;base64,...` is decoded, its
       `currentColor` is replaced with the light ink colour, and re-encoded;
    2. resume-dark.css is appended so it wins over the light theme.

Usage:
    python3 make-dark.py Resume.html Resume-dark.html

Needs only the standard library.
"""

import base64
import pathlib
import re
import sys

INK = "#e3e6ea"          # same light ink as resume-dark.css
CSS = "resume-dark.css"  # looked up next to this script

DATA_SVG = re.compile(r"(data:image/svg\+xml[^\"']*?;base64,)([A-Za-z0-9+/=]+)")


def recolour(match):
    head, payload = match.group(1), match.group(2)
    try:
        svg = base64.b64decode(payload).decode("utf-8")
    except Exception:
        return match.group(0)
    if "currentColor" not in svg:
        return match.group(0)
    patched = svg.replace("currentColor", INK)
    return head + base64.b64encode(patched.encode("utf-8")).decode()


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__.strip().splitlines()[-1])

    src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    html = src.read_text(encoding="utf-8")
    html, count = DATA_SVG.subn(recolour, html)

    css = (pathlib.Path(__file__).parent / CSS).read_text(encoding="utf-8")
    block = f"<style>\n{css}\n</style>"
    html = html.replace("</head>", block + "</head>", 1) if "</head>" in html else block + html

    dst.write_text(html, encoding="utf-8")
    print(f"recoloured {count} inline SVG(s) -> {dst}")


if __name__ == "__main__":
    main()