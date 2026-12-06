#!/usr/bin/env python3
"""Deep-dive PDF for the 6 Dec 2026 Aristotle and Plato lesson.

Cream page, serif type, rust headings. Header and footer carry
faria.jbf.com and jbf@jbf.com.

Run with the WeasyPrint environment, for example:
  /workspace/franzen_pdf_env/bin/python print/render_aristotle_plato_pdf.py
"""
from pathlib import Path
import cairosvg
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "public" / "img"
FIG = ROOT / "print" / "aristotle_plato_figures"
HTML_PATH = ROOT / "print" / "aristotle_plato_lesson.html"
OUT = ROOT / "public" / "downloads" / "Aristotle_and_Plato_Forms_Polity_and_the_Middle_Faria_Lesson_2026-12-06.pdf"

SVG_NAMES = [
    "Aristotle_Six_Forms_of_Government_Faria_2026-12-06.svg",
    "Plato_Republic_VIII_Decline_of_the_City_Faria_2026-12-06.svg",
    "Pew_American_Middle_Class_Share_1971_2023_Faria_2026-12-06.svg",
]

def main():
    FIG.mkdir(parents=True, exist_ok=True)
    for name in SVG_NAMES:
        dest = FIG / name.replace(".svg", ".png")
        cairosvg.svg2png(url=str(IMG / name), write_to=str(dest), output_width=2400)
        print("wrote", dest)
    if not HTML_PATH.exists():
        raise SystemExit(f"missing layout file: {HTML_PATH}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    HTML(filename=str(HTML_PATH), base_url=str(ROOT)).write_pdf(str(OUT))
    print(OUT, OUT.stat().st_size)

if __name__ == "__main__":
    main()
