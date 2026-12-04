#!/usr/bin/env python3
"""Deep-dive PDF for Topic 144, in the shared Faria print style.

Cream page, serif type, rust headings. Header and footer carry
faria.jbf.com and jbf@jbf.com.

Run with the WeasyPrint environment, for example:
  /workspace/franzen_pdf_env/bin/python print/render_moon_illusion_pdf.py
"""
from pathlib import Path
import cairosvg
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "public" / "img"
FIG = ROOT / "print" / "moon_illusion_figures"
HTML_PATH = ROOT / "print" / "moon_illusion_lesson.html"
OUT = ROOT / "public" / "downloads" / "Moon_Illusion_and_Orange_Moon_Faria_Lesson_2026-12-04.pdf"

SVG_NAMES = [
    "Moon_Illusion_Flattened_Sky_Dome_Faria_2026-12-04.svg",
    "Orange_Moon_Long_Air_Path_Faria_2026-12-04.svg",
]

def main():
    FIG.mkdir(parents=True, exist_ok=True)
    for name in SVG_NAMES:
        dest = FIG / name.replace(".svg", ".png")
        cairosvg.svg2png(url=str(IMG / name), write_to=str(dest), output_width=2200)
        print("wrote", dest)
    squash = FIG / "same_width_squash.svg"
    if squash.exists():
        cairosvg.svg2png(url=str(squash), write_to=str(FIG / "same_width_squash.png"), output_width=1600)
        print("wrote", FIG / "same_width_squash.png")
    if not HTML_PATH.exists():
        raise SystemExit(f"missing layout file: {HTML_PATH}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    HTML(filename=str(HTML_PATH), base_url=str(ROOT)).write_pdf(str(OUT))
    print(OUT, OUT.stat().st_size)

if __name__ == "__main__":
    main()
