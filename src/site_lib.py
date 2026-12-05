# -*- coding: utf-8 -*-
"""Shell, stylesheet and scripts for the BITSAT revision site.

One self-contained HTML file per page: no framework, no CDN, no build step.
The maths is the same hand-built CSS as doc_lib, so a page opens offline.
State that belongs to the reader - which solutions are open, which questions are
marked done, the answers on a mock test - lives in localStorage under a key the
page names, so two pages never tread on each other.
"""
import html as _html, re

def esc(s):   return _html.escape(str(s), quote=False)
def slug(s):  return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")

SUBJECTS = ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning"]
NICE = {"English-Proficiency": "English Proficiency", "Logical-Reasoning": "Logical Reasoning"}
ACCENT = {   # one hue per subject, carried through the whole site
 "Physics":            ("#1f5d8c", "#e8f1f8"),
 "Chemistry":          ("#0e7c6b", "#e5f4f1"),
 "Mathematics":        ("#8a4b16", "#fbefe4"),
 "English-Proficiency":("#6b3f8c", "#f2ebf8"),
 "Logical-Reasoning":  ("#9a3a1e", "#fdeee8"),
}

CSS = """
:root{--ink:#17181a;--dim:#5b6470;--rule:#e0e4ea;--bg:#fff;--panel:#f6f8fa;
 --soft:#eef3f8;--ok:#0e7c6b;--bad:#b3261e;--accent:#1f5d8c;--tint:#e8f1f8}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:4.4rem}
body{margin:0;background:var(--bg);color:var(--ink);
 font:16px/1.6 "Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif}
.ui{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--accent)}
.wrap{max-width:60rem;margin:0 auto;padding:1.4rem 1.1rem 6rem}
header.top{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.96);
 backdrop-filter:blur(6px);border-bottom:1px solid var(--rule)}
.topin{max-width:60rem;margin:0 auto;padding:.5rem 1.1rem;display:flex;gap:.8rem;
 align-items:center;flex-wrap:wrap;font-family:system-ui,sans-serif;font-size:.86rem}
.topin a{color:var(--dim);text-decoration:none;white-space:nowrap}
.topin a:hover{color:var(--accent)}
.topin a.here{color:var(--accent);font-weight:650}
.brand{font-weight:800;letter-spacing:-.02em;color:var(--ink)!important;margin-right:.3rem}
h1{font-size:1.95rem;line-height:1.15;margin:1.2rem 0 .3rem;letter-spacing:-.015em}
h1 .sub{display:block;font-size:.92rem;font-weight:400;color:var(--dim);margin-top:.5rem;
 font-family:system-ui,sans-serif;letter-spacing:0}
h2{font-size:1.3rem;margin:2.4rem 0 .5rem;padding-bottom:.25rem;border-bottom:2px solid var(--accent)}
h3{font-size:1.02rem;margin:1.5rem 0 .35rem;color:var(--accent)}
p{margin:.5rem 0}
.lede{color:var(--dim);font-family:system-ui,sans-serif;font-size:.93rem}
.note{background:var(--panel);border-left:3px solid var(--accent);padding:.65rem .85rem;
 margin:1rem 0;font-family:system-ui,sans-serif;font-size:.9rem}
.note b{color:var(--accent)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:.9rem;margin:1.2rem 0}
.card{border:1px solid var(--rule);border-radius:9px;padding:1rem;text-decoration:none;
 color:inherit;display:block;transition:.14s}
.card:hover{border-color:var(--accent);transform:translateY(-2px);box-shadow:0 4px 14px rgba(0,0,0,.06)}
.card .nm{font-weight:700;font-size:1.06rem}
.card .mt{font-family:system-ui,sans-serif;font-size:.82rem;color:var(--dim);margin-top:.3rem}
.chipbar{position:sticky;top:2.6rem;z-index:30;background:rgba(255,255,255,.97);
 border-bottom:1px solid var(--rule);margin:0 -1.1rem 1rem;padding:.5rem 1.1rem;
 display:flex;gap:.35rem;overflow-x:auto;scrollbar-width:thin}
.chip{font-family:system-ui,sans-serif;font-size:.76rem;white-space:nowrap;padding:.25rem .55rem;
 border:1px solid var(--rule);border-radius:999px;color:var(--dim);text-decoration:none;background:#fff}
.chip:hover{border-color:var(--accent);color:var(--accent)}
.tools{display:flex;gap:.5rem;align-items:center;flex-wrap:wrap;margin:.8rem 0 .2rem;
 font-family:system-ui,sans-serif;font-size:.85rem}
.tools input[type=search]{flex:1 1 14rem;padding:.42rem .6rem;border:1px solid var(--rule);
 border-radius:7px;font:inherit}
button{font:inherit;font-family:system-ui,sans-serif;cursor:pointer;border-radius:7px;
 border:1px solid var(--rule);background:#fff;color:var(--ink);padding:.36rem .7rem}
button:hover{border-color:var(--accent);color:var(--accent)}
button.pri{background:var(--accent);color:#fff;border-color:var(--accent);font-weight:600}
button.pri:hover{opacity:.9;color:#fff}
.tag{display:inline-block;font-family:system-ui,sans-serif;font-size:.68rem;letter-spacing:.04em;
 text-transform:uppercase;background:var(--soft);color:var(--dim);border-radius:3px;
 padding:.08rem .38rem;margin-right:.3rem}
.tag.hot{background:#fdecea;color:#9a3a1e}
.tag.core{background:var(--tint);color:var(--accent)}
.concept{border:1px solid var(--rule);border-radius:8px;padding:.8rem .95rem;margin:.8rem 0}
.concept .nm{font-weight:700}
.dm{text-align:center;margin:.6rem 0;font-size:1.01rem}
.fr{display:inline-block;vertical-align:-0.52em;text-align:center;margin:0 .18em;line-height:1.12}
.fr .nu{display:block;padding:0 .25em;border-bottom:1.3px solid currentColor}
.fr .de{display:block;padding:0 .25em}
.rad{white-space:nowrap}.rad .rx{border-top:1.3px solid currentColor;padding:0 .12em .02em}
.vec{position:relative;white-space:nowrap}
.vec::after{content:"\\2192";position:absolute;left:0;right:0;top:-.72em;font-size:.72em;text-align:center}
.ex{background:var(--panel);border-radius:6px;padding:.6rem .8rem;margin:.6rem 0 .2rem;font-size:.95rem}
.ex .q{font-weight:650}.ex .a{margin-top:.35rem;font-weight:700;color:var(--ok)}
.trap{font-size:.88rem;color:#9a3a1e;margin-top:.4rem;font-family:system-ui,sans-serif}
/* ---- question cards ---- (.qc, not .q: .ex .q is the example question) */
.qc{border:1px solid var(--rule);border-left:3px solid var(--rule);border-radius:8px;
 padding:.8rem .95rem;margin:.8rem 0}
.qc.done{border-left-color:var(--ok);background:#fcfefd}
.qc.part{background:#fcfcfd;border-style:dashed}
.qc.part .stem{font-weight:500;color:#44484e}
details.partial{margin:1.2rem 0;border:1px dashed var(--rule);border-radius:8px;padding:.5rem .8rem}
details.partial summary{cursor:pointer;font-family:system-ui,sans-serif;font-size:.88rem;
 color:var(--dim);font-weight:600}
details.partial[open] summary{margin-bottom:.5rem}
.qc .qh{display:flex;gap:.5rem;align-items:baseline;font-family:system-ui,sans-serif;
 font-size:.74rem;color:var(--dim);margin-bottom:.35rem;flex-wrap:wrap}
.qc .qn{font-weight:700;color:var(--accent);font-size:.82rem}
.qc .stem{font-weight:600}
.opts{list-style:none;margin:.5rem 0 0;padding:0}
.opts li{margin:.2rem 0;padding:.2rem .45rem;border-radius:5px;font-size:.95rem}
.opts li .k{font-weight:700;color:var(--dim);margin-right:.35rem}
.opts li.right{background:#e8f6f1}
.opts li.right .k{color:var(--ok)}
.qa{margin-top:.55rem;display:flex;gap:.4rem;flex-wrap:wrap}
.sol{display:none;margin-top:.6rem;border-top:1px dashed var(--rule);padding-top:.55rem}
.qc.open .sol{display:block}
.sol .ans{font-weight:700;color:var(--ok);margin-bottom:.3rem;font-family:system-ui,sans-serif}
.sol pre{white-space:pre-wrap;word-break:break-word;font:13px/1.5 ui-monospace,
 "SF Mono",Menlo,Consolas,monospace;background:var(--panel);padding:.6rem .7rem;
 border-radius:6px;margin:.3rem 0;overflow-x:auto}
.sol .tip{font-family:system-ui,sans-serif;font-size:.86rem;background:var(--tint);
 border-radius:6px;padding:.45rem .6rem;margin-top:.4rem}
.nosol{font-family:system-ui,sans-serif;font-size:.85rem;color:var(--dim);font-style:italic}
.src{font-family:system-ui,sans-serif;font-size:.76rem;color:var(--dim);margin-top:.45rem}
.src a{color:var(--dim)}
.empty{color:var(--dim);font-style:italic;font-family:system-ui,sans-serif;font-size:.9rem}
table{border-collapse:collapse;width:100%;margin:.9rem 0;font-size:.88rem;font-family:system-ui,sans-serif}
th,td{border-bottom:1px solid var(--rule);padding:.38rem .45rem;text-align:left;vertical-align:top}
th{background:var(--soft);font-size:.74rem;text-transform:uppercase;letter-spacing:.03em;color:var(--dim)}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.foot{color:var(--dim);font-size:.83rem;margin-top:3.5rem;border-top:1px solid var(--rule);
 padding-top:.8rem;font-family:system-ui,sans-serif}
@media (max-width:620px){.wrap{padding:1rem .8rem 4rem}h1{font-size:1.55rem}}
@media print{
 header.top,.chipbar,.tools,.qa,.card:hover{display:none!important}
 .sol{display:block!important}
 .qc,.concept,.ex{break-inside:avoid}
 a{color:inherit;text-decoration:none}
}
"""

NAV = [("index.html", "Home"), ("physics.html", "Physics"), ("chemistry.html", "Chemistry"),
       ("mathematics.html", "Maths"), ("english-proficiency.html", "English"),
       ("logical-reasoning.html", "Reasoning"), ("mock-tests.html", "Mock tests"),
       ("papers.html", "Papers")]

def nav(here):
    out = ['<header class="top"><div class="topin">',
           '<a class="brand" href="index.html">BITSAT</a>']
    for href, label in NAV[1:]:
        cls = ' class="here"' if href == here else ""
        out.append(f'<a{cls} href="{href}">{esc(label)}</a>')
    out.append("</div></header>")
    return "".join(out)

def page(title, here, body, accent=None, foot="", extra_css="", script=""):
    a, tint = accent or ("#1f5d8c", "#e8f1f8")
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<style>{CSS}
:root{{--accent:{a};--tint:{tint}}}
{extra_css}</style>
</head><body>
{nav(here)}
<div class="wrap">
{body}
<p class="foot">{foot}</p>
</div>
<script>{script}</script>
</body></html>
"""

# ------------------------------------------------------------- shared script
REVISION_JS = """
(function(){
 var KEY=%KEY%;
 var st={}; try{ st=JSON.parse(localStorage.getItem(KEY)||'{}'); }catch(e){ st={}; }
 function save(){ try{ localStorage.setItem(KEY,JSON.stringify(st)); }catch(e){} }
 document.addEventListener('click',function(ev){
   var b=ev.target.closest('[data-act]'); if(!b) return;
   var card=b.closest('.qc'); var id=card&&card.id;
   if(b.dataset.act==='sol'){ card.classList.toggle('open');
     b.textContent=card.classList.contains('open')?'Hide solution':'Show solution'; }
   if(b.dataset.act==='done'){ card.classList.toggle('done');
     st[id]=card.classList.contains('done')||undefined; if(!st[id])delete st[id]; save();
     b.textContent=card.classList.contains('done')?'Done \\u2713':'Mark done'; }
   if(b.dataset.act==='allsol'){ var on=b.dataset.on!=='1'; b.dataset.on=on?'1':'0';
     b.textContent=on?'Hide all solutions':'Reveal all solutions';
     document.querySelectorAll('.qc').forEach(function(q){ q.classList.toggle('open',on);
       var s=q.querySelector('[data-act=sol]'); if(s)s.textContent=on?'Hide solution':'Show solution';}); }
 });
 Object.keys(st).forEach(function(id){ var c=document.getElementById(id);
   if(c){ c.classList.add('done'); var b=c.querySelector('[data-act=done]');
          if(b)b.textContent='Done \\u2713'; } });
 var box=document.getElementById('filter');
 if(box) box.addEventListener('input',function(){
   var t=box.value.trim().toLowerCase();
   document.querySelectorAll('.qc').forEach(function(q){
     q.style.display=(!t||q.textContent.toLowerCase().indexOf(t)>=0)?'':'none'; });
   document.querySelectorAll('section.ch').forEach(function(s){
     var any=Array.prototype.some.call(s.querySelectorAll('.qc'),function(q){return q.style.display!=='none';});
     s.style.display=(!t||any)?'':'none'; });
 });
})();
"""
