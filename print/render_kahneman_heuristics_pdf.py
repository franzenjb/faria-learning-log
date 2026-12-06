#!/usr/bin/env python3
"""Deep-dive PDF for Topic 145, in the shared Faria print style.

Cream page, serif type, rust headings. Header and footer carry
faria.jbf.com and jbf@jbf.com.

Run with the WeasyPrint environment, for example:
  /workspace/franzen_pdf_env/bin/python print/render_kahneman_heuristics_pdf.py
"""
from pathlib import Path
import cairosvg
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "public" / "img"
FIG = ROOT / "print" / "kahneman_heuristics_figures"
HTML_PATH = ROOT / "print" / "kahneman_heuristics_lesson.html"
OUT = ROOT / "public" / "downloads" / "Kahneman_Tversky_Heuristics_and_Biases_Faria_Lesson_2026-12-05.pdf"

SVG_NAMES = [
    "Kahneman_Tversky_Same_Surgery_Two_Frames_Faria_2026-12-05.svg",
    "Kahneman_Tversky_A_Hundred_Lindas_Faria_2026-12-05.svg",
    "Kahneman_Tversky_Asian_Disease_Problem_Faria_2026-12-05.svg",
    "Kahneman_Tversky_Heat_and_Tornado_Fatalities_Faria_2026-12-05.svg",
    "Kahneman_Tversky_Flood_Insurance_After_a_Flood_Faria_2026-12-05.svg",
    "Kahneman_Tversky_Regression_to_the_Mean_Landings_Faria_2026-12-05.svg",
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
