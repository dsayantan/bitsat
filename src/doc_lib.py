# -*- coding: utf-8 -*-
"""Shared HTML shell and maths helpers for the BITSAT documents.

No MathJax, no KaTeX, no CDN: the maths is hand-built from CSS, the same way the
rest of this repository does it, so a document opens offline and prints cleanly.
Light palette only.

The helpers are deliberately small:
  f(n, d)    stacked fraction
  sup/sub    powers and indices
  rt(x)      square root with an overline
  vec(x)     vector arrow
  dm(...)    a display line, centred, for a formula that deserves its own line
"""
import html as _html

# ----------------------------------------------------------------- maths bits
def esc(s):
    return _html.escape(str(s), quote=False)

def f(n, d):
    return f'<span class="fr"><span class="nu">{n}</span><span class="de">{d}</span></span>'

def sup(x):  return f"<sup>{x}</sup>"
def sub(x):  return f"<sub>{x}</sub>"
def rt(x):   return f'<span class="rad">&radic;<span class="rx">{x}</span></span>'
def vec(x):  return f'<span class="vec">{x}</span>'
def dm(*lines): return '<div class="dm">' + "<br>".join(lines) + "</div>"
def u(x):    return f'<span class="unit">{x}</span>'

CSS = """
:root{
  --ink:#1a1a1a; --dim:#5b6470; --rule:#d8dde4; --bg:#ffffff; --panel:#f6f8fa;
  --accent:#1f5d8c; --accent2:#0e7c6b; --warn:#9a3a1e; --soft:#eef3f8;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
  font:16px/1.62 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;}
.wrap{max-width:52rem;margin:0 auto;padding:2.4rem 1.2rem 5rem;}
h1{font-size:1.9rem;line-height:1.2;margin:0 0 .3rem;letter-spacing:-.01em}
h1 .sub{display:block;font-size:.95rem;font-weight:400;color:var(--dim);margin-top:.45rem;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif;letter-spacing:0}
h2{font-size:1.28rem;margin:2.6rem 0 .6rem;padding-bottom:.3rem;border-bottom:2px solid var(--accent);}
h3{font-size:1.06rem;margin:1.8rem 0 .4rem;color:var(--accent);}
h4{font-size:.98rem;margin:1.2rem 0 .3rem;}
p{margin:.55rem 0}
a{color:var(--accent)}
.lede{color:var(--dim);font-size:.96rem;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif;}
.note{background:var(--panel);border-left:3px solid var(--accent);padding:.7rem .9rem;
  margin:1rem 0;font-size:.92rem;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;}
.note b{color:var(--accent)}
.warnbox{background:#fdf4f0;border-left:3px solid var(--warn);}
.warnbox b{color:var(--warn)}
table{border-collapse:collapse;width:100%;margin:1rem 0;font-size:.9rem;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif;}
th,td{border-bottom:1px solid var(--rule);padding:.42rem .5rem;text-align:left;vertical-align:top}
th{background:var(--soft);font-weight:600;font-size:.82rem;text-transform:uppercase;
  letter-spacing:.03em;color:var(--dim);border-bottom:2px solid var(--rule)}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.unit td{background:#fbfcfd;font-weight:600}
tbody tr:hover{background:#fcfdff}
.bar{display:inline-block;height:.62rem;background:var(--accent);border-radius:1px;
  vertical-align:middle;min-width:1px}
.bar.r{background:var(--accent2);opacity:.65}
.tag{display:inline-block;font-size:.7rem;letter-spacing:.04em;text-transform:uppercase;
  font-family:system-ui,sans-serif;background:var(--soft);color:var(--dim);
  border-radius:3px;padding:.1rem .4rem;margin-right:.35rem}
.tag.hot{background:#fdecea;color:#9a3a1e}
.tag.core{background:#e7f2f8;color:var(--accent)}
ul,ol{margin:.5rem 0 .5rem 1.15rem;padding:0}
li{margin:.24rem 0}
.concept{border:1px solid var(--rule);border-radius:6px;padding:.85rem 1rem;margin:1rem 0;}
.concept > .name{font-weight:700;font-size:1.02rem}
.concept .idea{margin:.35rem 0 .1rem}
.dm{text-align:center;margin:.7rem 0;font-size:1.02rem}
.fr{display:inline-block;vertical-align:-0.52em;text-align:center;margin:0 .18em;line-height:1.12}
.fr .nu{display:block;padding:0 .25em;border-bottom:1.3px solid currentColor}
.fr .de{display:block;padding:0 .25em}
.rad{white-space:nowrap}
.rad .rx{border-top:1.3px solid currentColor;padding:0 .12em .02em}
.vec{position:relative;white-space:nowrap}
.vec::after{content:"\\2192";position:absolute;left:0;right:0;top:-.72em;font-size:.72em;text-align:center}
.unit{font-style:normal;color:var(--dim)}
.ex{background:var(--panel);border-radius:5px;padding:.7rem .9rem;margin:.7rem 0 .2rem;
  font-size:.94rem}
.ex .q{font-weight:600}
.ex .s{margin-top:.4rem}
.ex .a{margin-top:.4rem;font-weight:700;color:var(--accent2)}
.trap{font-size:.89rem;color:var(--warn);margin-top:.45rem;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif;}
.asked{font-size:.86rem;color:var(--dim);margin:.5rem 0 0;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif;}
.asked li{margin:.18rem 0}
.toc{columns:2;column-gap:2rem;font-size:.92rem;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif;}
.toc a{text-decoration:none}
.toc div{break-inside:avoid;margin:.18rem 0}
hr{border:0;border-top:1px solid var(--rule);margin:2.4rem 0}
.foot{color:var(--dim);font-size:.85rem;margin-top:3rem;
  font-family:system-ui,-apple-system,"Segoe UI",sans-serif;}
code{font-family:"SF Mono",Menlo,Consolas,monospace;font-size:.88em;background:var(--soft);
  padding:.06em .3em;border-radius:3px}
@media (max-width:640px){ .toc{columns:1} .wrap{padding:1.5rem .9rem 3rem} }
@media print{
  /* Paper, not a screen dump. The page box is set by the PDF builder (A4 with
     real margins and a page number in the footer), so nothing here fights it. */
  @page{ size:A4 }
  body{font-size:10.2pt;line-height:1.5}
  .wrap{max-width:none;padding:0}
  h1{font-size:19pt} h2{font-size:13pt;margin-top:1.5em} h3{font-size:11pt}
  /* a heading must not be the last thing on a sheet */
  h1,h2,h3,h4{break-after:avoid;page-break-after:avoid}
  /* a chapter heading and its weightage line must travel with the first block
     under them, or the heading is stranded alone at the foot of a sheet */
  .chlede{break-after:avoid;page-break-after:avoid;break-inside:avoid}
  .concept,.ex,.note,table,.dm{break-inside:avoid;page-break-inside:avoid}
  p,li{orphans:3;widows:3}
  /* the tints are what separate an example from the prose - keep them */
  .concept,.ex,.note,th,tr.unit td,.bar{
    -webkit-print-color-adjust:exact;print-color-adjust:exact}
  a{color:inherit;text-decoration:none}
  .toc{columns:2}
  .foot{border-top:1px solid var(--rule);padding-top:.5em}
  /* opt-in: start every chapter on a fresh sheet (build_pdfs.py --chapter-breaks) */
  body.chbreaks h2.ch{break-before:page;page-break-before:always}
  body.chbreaks h2.ch:first-of-type{break-before:auto;page-break-before:auto}
}
"""

def page(title, subtitle, body, foot=""):
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<style>{CSS}</style>
</head><body><div class="wrap">
<h1>{esc(title)}<span class="sub">{subtitle}</span></h1>
{body}
<p class="foot">{foot}</p>
</div></body></html>
"""

def bar(value, scale, cls=""):
    w = max(1, round(value * scale))
    return f'<span class="bar {cls}" style="width:{w}px"></span>'

def slug(s):
    import re
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
