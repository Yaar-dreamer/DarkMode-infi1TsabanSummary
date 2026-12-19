#!/usr/bin/env python3
"""Build the dark-mode page: upstream index.html + dark/dark.css -> ./index.html

Usage: python3 dark/build.py <upstream-index.html> <output-index.html>
"""
import pathlib
import sys

src, out = map(pathlib.Path, sys.argv[1:3])
css = (pathlib.Path(__file__).parent / "dark.css").read_text(encoding="utf-8")
html = src.read_text(encoding="utf-8")

# Remove the light color-scheme hint so the browser's own widgets go dark too.
html = html.replace("color-scheme: light;", "color-scheme: dark;", 1)

inject = (
    '\n  <meta name="theme-color" content="#05080f">\n'
    f'  <style id="dark-mode">\n{css}  </style>\n'
)
marker = "</head>"
if marker not in html:
    sys.exit("upstream index.html has no </head>; refusing to build")
html = html.replace(marker, inject + marker, 1)

out.write_text(html, encoding="utf-8")
print(f"built {out} ({len(html):,} chars)")
