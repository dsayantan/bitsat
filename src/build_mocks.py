# -*- coding: utf-8 -*-
"""Build the three mock papers and their hub page into BITSAT/site/.

Each paper is the real BITSAT shape - 130 questions in the official section
order, 3 hours, +3 for a correct answer and -1 for a wrong one - and behaves the
way the exam does: an instructions gate, a clock that submits the paper when it
runs out, answers that can be changed freely with **nothing marked until you
submit**, and a marked paper that opens the working on every question, right or
wrong, so it doubles as the review.

The state machine lives in localStorage. A stored state of `running` seen at
load time means the candidate left without submitting, so the attempt is
finalised there and then - the recovery is in the **load path**, not in a
beforeunload handler, because those are unreliable on mobile while the next load
always runs.
"""
import os, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_lib as S
from mock_kit import SHAPE, rotate, MARKS_RIGHT, MARKS_WRONG, MINUTES
import verify_mocks as V

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(os.path.dirname(HERE), "site")


def paper(n):
    """[(subject, question, printed options, answer letter)] in exam order."""
    out = []
    for subject, _ in SHAPE:
        for q in V.load(subject)[n - 1]:
            opts, letter = rotate(q, 0)
            out.append((subject, q, opts, letter))
    return out


TEST_JS = r"""
(function(){
 var KEY='bitsat-mock-%N%-v1', MIN=%MIN%, N=%COUNT%;
 var ANS=%ANS%, SUBJ=%SUBJ%;
 var st=null;
 function load(){ try{ return JSON.parse(localStorage.getItem(KEY)||'null'); }catch(e){ return null; } }
 function save(){ try{ localStorage.setItem(KEY,JSON.stringify(st)); }catch(e){} }
 function $(id){ return document.getElementById(id); }

 function fmt(s){ s=Math.max(0,Math.round(s));
   var h=Math.floor(s/3600), m=Math.floor(s%3600/60), x=s%60;
   return (h?h+':':'')+(h?String(m).padStart(2,'0'):m)+':'+String(x).padStart(2,'0'); }

 function start(){
   st={state:'running', deadline:Date.now()+MIN*60000, picks:{}};
   save(); show('paper'); tick(); render();
 }
 function show(w){
   $('gate').hidden = w!=='gate'; $('paper').hidden = w!=='paper';
   $('bar').hidden = w!=='paper'; $('result').hidden = w!=='result';
   if(w==='result') $('paper').hidden=false;
 }
 var timer=null;
 function paint(){
   // re-read the deadline from storage every time rather than capturing it, so the
   // clock cannot drift and stops the moment the attempt is finalised elsewhere
   var s=load();
   if(!s||s.state!=='running'){ if(timer) clearInterval(timer); return false; }
   var left=(s.deadline-Date.now())/1000;
   $('clock').textContent=fmt(left);
   if(left<=0){ if(timer) clearInterval(timer); finish(true); return false; }
   return true;
 }
 function tick(){
   if(timer) clearInterval(timer);
   paint();                      // show the full time at once, not after the first tick
   timer=setInterval(paint,500);
 }
 function render(){
   document.querySelectorAll('.qc').forEach(function(card){
     var i=card.dataset.i, pick=st.picks[i];
     card.querySelectorAll('.opt').forEach(function(li){
       li.classList.toggle('picked', li.dataset.k===pick); });
   });
   var done=Object.keys(st.picks).length;
   $('count').textContent=done+' / '+N+' answered';
 }
 function finish(auto){
   var s=load()||st; if(!s) return;
   s.state='done'; st=s; save();
   if(timer) clearInterval(timer);
   var right=0,wrong=0,blank=0, per={};
   Object.keys(SUBJ).forEach(function(k){ per[SUBJ[k]]=per[SUBJ[k]]||{r:0,w:0,b:0}; });
   for(var i=1;i<=N;i++){
     var p=s.picks[i], sub=SUBJ[i], c=per[sub];
     if(!p){ blank++; c.b++; }
     else if(p===ANS[i]){ right++; c.r++; }
     else { wrong++; c.w++; }
   }
   var score=right*%RIGHT%+wrong*(%WRONG%);
   var rows='';
   Object.keys(per).forEach(function(k){ var c=per[k];
     rows+='<tr><td>'+k.replace(/-/g,' ')+'</td><td class="n">'+c.r+'</td><td class="n">'+c.w+
           '</td><td class="n">'+c.b+'</td><td class="n">'+(c.r*%RIGHT%+c.w*(%WRONG%))+'</td></tr>'; });
   $('result').innerHTML='<h2>'+(auto?'Time up &mdash; paper submitted automatically':'Your paper')+
     '</h2><p class="big">'+score+' <span>out of '+(N*%RIGHT%)+'</span></p>'+
     '<p class="lede">'+right+' correct, '+wrong+' wrong, '+blank+' not attempted. '+
     'Every question below now shows the answer and the working, right or wrong.</p>'+
     '<table><thead><tr><th>Section</th><th class="n">Right</th><th class="n">Wrong</th>'+
     '<th class="n">Blank</th><th class="n">Marks</th></tr></thead><tbody>'+rows+'</tbody></table>'+
     '<p><button class="pri" data-act="again">Clear and sit it again</button></p>';
   document.querySelectorAll('.qc').forEach(function(card){
     var i=card.dataset.i, pick=s.picks[i], ans=ANS[i];
     card.classList.add('marked','open');
     card.querySelectorAll('.opt').forEach(function(li){
       if(li.dataset.k===ans) li.classList.add('right');
       if(li.dataset.k===pick && pick!==ans) li.classList.add('wrong'); });
   });
   show('result');
   window.scrollTo(0,0);          // the score must not be 130 questions below
 }

 document.addEventListener('click',function(ev){
   var t=ev.target;
   if(t.closest('[data-act=begin]')){ start(); return; }
   if(t.closest('[data-act=submit]')){
     var done=Object.keys(st.picks||{}).length;
     if(done<N && !confirm((N-done)+' question'+(N-done===1?'':'s')+
        ' are unanswered. Submit anyway?')) return;
     finish(false); return; }
   if(t.closest('[data-act=again]')){
     try{ localStorage.removeItem(KEY); }catch(e){}
     location.reload(); return; }
   var li=t.closest('.opt');
   if(li && st && st.state==='running'){
     var card=li.closest('.qc'), i=card.dataset.i;
     st.picks[i] = (st.picks[i]===li.dataset.k) ? undefined : li.dataset.k;
     if(!st.picks[i]) delete st.picks[i];
     save(); render(); }
 });

 // Recovery runs on load, not on unload: pagehide is unreliable, this is not.
 var s=load();
 if(s && s.state==='running'){
   st=s;
   if(Date.now()>=s.deadline){ finish(true); }
   else { show('paper'); tick(); render(); }
 } else if(s && s.state==='done'){
   st=s; finish(false);
 } else { show('gate'); }
})();
"""

EXTRA_CSS = """
.gatebox{border:1px solid var(--rule);border-radius:10px;padding:1.2rem 1.3rem;margin:1.2rem 0}
.gatebox ul{font-family:system-ui,sans-serif;font-size:.92rem}
#bar{position:sticky;top:2.6rem;z-index:35;background:rgba(255,255,255,.97);
 border-bottom:1px solid var(--rule);margin:0 -1.1rem 1rem;padding:.5rem 1.1rem;
 display:flex;gap:.8rem;align-items:center;font-family:system-ui,sans-serif;font-size:.88rem}
#clock{font-variant-numeric:tabular-nums;font-weight:700;font-size:1.05rem;color:var(--accent)}
#count{color:var(--dim)}
#bar .sp{flex:1}
.sec{margin:2rem 0 .6rem;padding-bottom:.25rem;border-bottom:2px solid var(--accent);
 font-size:1.2rem;font-weight:700}
.opts li.opt{cursor:pointer;border:1px solid transparent}
.opts li.opt:hover{background:var(--soft)}
.opts li.picked{background:var(--tint);border-color:var(--accent)}
.qc.marked .opts li.right{background:#e8f6f1;border-color:var(--ok)}
.qc.marked .opts li.right .k{color:var(--ok)}
.qc.marked .opts li.wrong{background:#fdecea;border-color:var(--bad)}
.qc.marked .opts li.wrong .k{color:var(--bad)}
.qc .sol{display:none}
.qc.marked .sol{display:block}
p.big{font-size:2.6rem;font-weight:800;margin:.2rem 0;letter-spacing:-.02em}
p.big span{font-size:1rem;font-weight:400;color:var(--dim)}
#result{border:1px solid var(--rule);border-radius:10px;padding:1rem 1.2rem;margin-bottom:1.5rem}
"""


def mock_page(n):
    qs = paper(n)
    ans = {str(i): letter for i, (_, _, _, letter) in enumerate(qs, 1)}
    subj = {str(i): s for i, (s, _, _, _) in enumerate(qs, 1)}
    body = [f'<h1>BITSAT Mock Test {n}<span class="sub">130 questions &middot; 3 hours &middot; '
            f'+{MARKS_RIGHT} for a correct answer, {MARKS_WRONG} for a wrong one. '
            f'Every question is rebuilt from a real past BITSAT question.</span></h1>']

    body.append('<div id="gate"><div class="gatebox">')
    body.append("<h2 style='margin-top:0'>Before you begin</h2><ul>")
    for li in [
      f"<b>{MINUTES} minutes</b> for <b>130 questions</b>. The clock starts when you press Begin "
      "and does not pause.",
      f"<b>+{MARKS_RIGHT}</b> for a correct answer, <b>{MARKS_WRONG}</b> for a wrong one, "
      "<b>0</b> for one left blank. Maximum 390.",
      "Sections in the exam order: Physics 30, Chemistry 30, English Proficiency 10, "
      "Logical Reasoning 20, Mathematics 40.",
      "Click an option to choose it, click it again to clear it. You may change any answer as "
      "often as you like &mdash; <b>nothing is marked until you submit</b>.",
      "If the time runs out the paper is submitted for you. If you close the tab mid-paper, the "
      "attempt is finalised when you next open the page.",
      "The marked paper shows the answer and the working on <i>every</i> question, so it doubles "
      "as the review.",
      "<b>The Logical Reasoning section is all verbal.</b> About a third of the real section is "
      "non-verbal &mdash; figure series, matrices, paper folding &mdash; which cannot be reproduced "
      "here without the original artwork, so that share is given to the verbal types instead.",
    ]:
        body.append(f"<li>{li}</li>")
    body.append("</ul><p><button class='pri' data-act='begin'>Begin the paper</button></p>")
    body.append("</div></div>")

    body.append('<div id="bar" hidden><span id="clock">&mdash;</span>'
                '<span id="count">0 / 130 answered</span><span class="sp"></span>'
                "<button class='pri' data-act='submit'>Submit</button></div>")
    body.append('<div id="result" hidden></div>')
    body.append('<div id="paper" hidden>')

    last = None
    for i, (subject, q, opts, letter) in enumerate(qs, 1):
        if subject != last:
            body.append(f'<div class="sec">{S.esc(S.NICE.get(subject, subject))}</div>')
            last = subject
        body.append(f'<article class="qc" id="m{i}" data-i="{i}">')
        body.append(f'<div class="qh"><span class="qn">Q{i}</span>'
                    f'<span>{S.esc(q.ch)}</span></div>')
        body.append(f'<div class="stem">{q.stem}</div>')
        body.append('<ul class="opts">')
        for k, text in zip("ABCD", opts):
            body.append(f'<li class="opt" data-k="{k}"><span class="k">({k})</span>{text}</li>')
        body.append("</ul>")
        body.append('<div class="sol">'
                    f'<div class="ans">Answer: ({letter}) {opts["ABCD".index(letter)]}</div>'
                    f"<p>{q.sol}</p>")
        if q.src:
            body.append(f'<p class="src">Rebuilt from: {S.esc(q.src)}</p>')
        body.append("</div></article>")
    body.append("</div>")

    script = (TEST_JS.replace("%N%", str(n)).replace("%MIN%", str(MINUTES))
              .replace("%COUNT%", str(len(qs)))
              .replace("%ANS%", json.dumps(ans)).replace("%SUBJ%", json.dumps(subj))
              .replace("%RIGHT%", str(MARKS_RIGHT)).replace("%WRONG%", str(MARKS_WRONG)))
    return S.page(f"BITSAT Mock Test {n}", "mock-tests.html", "\n".join(body),
                  accent=("#9a3a1e", "#fdeee8"), extra_css=EXTRA_CSS, script=script,
                  foot="Questions in <code>src/mock_*.py</code>, checked by "
                       "<code>src/verify_mocks.py</code>. Nothing here is an official BITSAT paper.")


def hub_page():
    counts = []
    for n in (1, 2, 3):
        qs = paper(n)
        ch = collections.Counter(q.ch for _, q, _, _ in qs)
        counts.append((len(qs), len(ch)))
    body = ['<h1>Three mock papers<span class="sub">130 questions, 3 hours, +3 and &minus;1 &mdash; '
            'the real BITSAT shape. Every question is rebuilt from a question a past BITSAT paper '
            'actually asked.</span></h1>']
    body.append('<div class="note"><b>How these were made.</b> Each question is taken from a real '
                'past BITSAT question in <code>Papers/</code> and rewritten &mdash; the numbers '
                'changed, or the wording &mdash; so that sitting the paper is not a memory test, '
                'while the concept examined is the one the exam actually examined. Each question '
                'names the past question it came from, under its solution. The chapter mix follows '
                'the weightage measured from the papers, not a guess.</div>')
    body.append('<div class="grid">')
    for n, (nq, nch) in enumerate(counts, 1):
        body.append(f'<a class="card" href="mock-{n}.html" style="border-top:3px solid #9a3a1e">'
                    f'<div class="nm">Mock Test {n}</div>'
                    f'<div class="mt">{nq} questions across {nch} chapters<br>'
                    f'{MINUTES} minutes &middot; 390 marks</div></a>')
    body.append("</div>")

    body.append("<h2>What is in each paper</h2>")
    rows = ['<table><thead><tr><th>Section</th><th class="n">Questions</th><th class="n">Marks</th>'
            '<th>Heaviest chapters</th></tr></thead><tbody>']
    for subject, n_per in SHAPE:
        ch = collections.Counter(q.ch for q in V.load(subject)[0])
        top = ", ".join(f"{c} ({k})" for c, k in ch.most_common(3))
        rows.append(f'<tr><td>{S.esc(S.NICE.get(subject, subject))}</td>'
                    f'<td class="n">{n_per}</td><td class="n">{n_per * MARKS_RIGHT}</td>'
                    f'<td style="font-size:.85em">{S.esc(top)}</td></tr>')
    rows.append(f'<tr><td><b>Total</b></td><td class="n"><b>130</b></td>'
                f'<td class="n"><b>390</b></td><td></td></tr></tbody></table>')
    body.append("".join(rows))
    body.append('<p class="lede"><b>The Logical Reasoning sections are all verbal.</b> About a '
                'third of the real section is non-verbal &mdash; figure series, matrices, paper '
                'folding, embedded figures &mdash; and those cannot be reproduced in text without '
                'the original artwork. That share is given to the verbal types, which the exam '
                'examines in the same proportion otherwise. For the non-verbal ones, work from the '
                'papers themselves in <code>Papers/</code>.</p>')
    return S.page("BITSAT mock tests", "mock-tests.html", "\n".join(body),
                  accent=("#9a3a1e", "#fdeee8"),
                  foot="Built by <code>src/build_mocks.py</code>; questions checked by "
                       "<code>src/verify_mocks.py</code>.")


def main():
    os.makedirs(SITE, exist_ok=True)
    open(os.path.join(SITE, "mock-tests.html"), "w").write(hub_page())
    for n in (1, 2, 3):
        open(os.path.join(SITE, f"mock-{n}.html"), "w").write(mock_page(n))
    return [len(paper(n)) for n in (1, 2, 3)]


if __name__ == "__main__":
    ns = main()
    for i, n in enumerate(ns, 1):
        print(f"  mock-{i}.html  {n} questions")
    print("wrote site/mock-tests.html and the three papers")
