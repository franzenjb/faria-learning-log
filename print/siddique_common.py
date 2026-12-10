"""Shared CSS and helpers for the 7 Dec 2026 Aquinas, Erasmus and Luther lesson PDFs."""
from pathlib import Path
CSS = '''
@page {
  size: letter;
  margin: 0.62in 0.66in 0.58in 0.66in;
  background: #fbf8f2;
  @top-left { content: "Faria  ·  faria.jbf.com"; font-family: "Liberation Serif", Georgia, serif; font-size: 9pt; color: #7a4b1e; }
  @top-right { content: "jbf@jbf.com"; font-family: "Liberation Serif", Georgia, serif; font-size: 9pt; color: #7a4b1e; }
  @bottom-left { content: "A lesson from faria.jbf.com"; font-family: "Liberation Serif", Georgia, serif; font-size: 8.5pt; color: #6b645a; }
  @bottom-right { content: counter(page) " / " counter(pages); font-family: "Liberation Serif", Georgia, serif; font-size: 8.5pt; color: #6b645a; }
}
html, body { background: #fbf8f2; }
body { font-family: "Liberation Serif", Georgia, serif; font-size: 11.5pt; line-height: 1.42; color: #22201c; }
h1 { font-weight: normal; font-size: 22pt; line-height: 1.15; color: #7a4b1e; margin: 0 0 0.12in; }
h2 { font-weight: normal; font-size: 15pt; line-height: 1.25; color: #7a4b1e; margin: 0.18in 0 0.06in; break-after: avoid; }
h3 { font-weight: normal; font-size: 12.5pt; color: #7a4b1e; margin: 0.12in 0 0.04in; break-after: avoid; }
p { margin: 0 0 0.08in; orphans: 3; widows: 3; }
ul, ol { margin: 0.04in 0 0.10in; padding-left: 0.22in; }
li { margin: 0.04in 0; }
a { color: #7a4b1e; text-decoration: none; }
.kicker { font-size: 10pt; color: #6b645a; margin: 0 0 0.08in; }
.lede { font-size: 12.5pt; line-height: 1.4; color: #3a342c; }
figure { margin: 0.08in 0 0.02in; break-inside: avoid; }
figure img { width: 100%; height: auto; display: block; }
figure img.wide { max-height: 5.1in; object-fit: contain; }
figure img.mid { max-height: 4.2in; object-fit: contain; }
figure img.short { max-height: 3.2in; object-fit: contain; }
figure img.portrait { width: auto; max-width: 100%; max-height: 5.0in; margin: 0 auto; }
figure img.tall { width: auto; max-width: 100%; max-height: 7.2in; margin: 0 auto; }
.pair { display: flex; gap: 0.18in; align-items: flex-start; break-inside: avoid; margin: 0.08in 0 0.04in; }
.pair figure { flex: 1; margin: 0; }
.pair img { width: auto; max-width: 100%; max-height: 3.1in; margin: 0 auto; }
p.cap { font-size: 9pt; line-height: 1.3; color: #6b645a; margin: 0 0 0.10in; break-before: avoid; }
table { border-collapse: collapse; width: 100%; margin: 0.06in 0 0.12in; font-size: 10pt; line-height: 1.32; }
tr { break-inside: avoid; }
th, td { border-bottom: 0.4pt solid #e6dfd2; text-align: left; padding: 0.04in 0.06in; vertical-align: top; }
th { color: #7a4b1e; font-weight: normal; }
.keep { break-inside: avoid; }
.sources p { font-size: 10pt; line-height: 1.28; margin: 0 0 0.04in; }
blockquote { margin: 0.06in 0 0.10in 0.14in; padding: 0 0 0 0.12in; border-left: 1.5pt solid #c4a574; }
blockquote p { margin: 0 0 0.06in; font-size: 11pt; line-height: 1.4; }
blockquote p:last-child { margin: 0; }
.note { font-size: 10pt; color: #6b645a; }
.pb { break-before: page; }
'''
def fig(src, cap, cls="wide"):
    return f'<figure><img class="{cls}" src="{src}" alt=""></figure><p class="cap">{cap}</p>'
def pair(a, b):
    def one(src, cap):
        return f'<figure><img src="{src}" alt=""><p class="cap" style="margin-top:0.05in">{cap}</p></figure>'
    return f'<div class="pair">{one(*a)}{one(*b)}</div>'
def doc(title, body):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>'
