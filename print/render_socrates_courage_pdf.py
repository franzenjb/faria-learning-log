#!/usr/bin/env python3
"""Deep-dive PDF for Topic 146, in the shared Faria print style.

Cream page, serif type, rust headings. Header and footer carry
faria.jbf.com and jbf@jbf.com.

Run with the WeasyPrint environment, for example:
  /workspace/franzen_pdf_env/bin/python print/render_socrates_courage_pdf.py
"""
from pathlib import Path
import cairosvg
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "public" / "img"
FIG = ROOT / "print" / "socrates_courage_figures"
HTML_PATH = ROOT / "print" / "socrates_courage_lesson.html"
OUT = ROOT / "public" / "downloads" / "Socrates_Courage_Trial_and_Death_Faria_Lesson_2026-12-05.pdf"

SVG_NAMES = [
    "Socrates_From_the_Thirty_to_the_Cup_Timeline_Faria_2026-12-05.svg",
    "Socrates_Jury_Votes_Known_and_Reconstructed_Faria_2026-12-05.svg",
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
