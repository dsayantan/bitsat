# -*- coding: utf-8 -*-
"""Build the revision site into BITSAT/site/.

    python3 build_site.py

One page per subject, chapter by chapter in weightage order. Each chapter gives
the concepts to know and then **every question on that chapter in the papers**,
with its options, its answer, the worked solution as the source gives it, and a
deep link to the exact page of the source PDF - which is typeset, where the
extracted text is not.
"""
import os, re, sys, json, html, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_lib as S
import concepts as K
import weightage as W

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = os.path.join(ROOT, "site")
PAGE = {"Physics": "physics.html", "Chemistry": "chemistry.html",
        "Mathematics": "mathematics.html", "English-Proficiency": "english-proficiency.html",
        "Logical-Reasoning": "logical-reasoning.html"}


def pdf_href(e):
    """…/Papers/<year>/<name>.pdf#page=N - browsers honour the page fragment."""
    if not e.get("src_paper"): return None
    y = e.get("src_year") or (e["years"][0] if e.get("years") else None)
    if not y: return None
    href = f"../Papers/{y}/{e['src_paper']}.pdf"
    if e.get("src_page"): href += f"#page={e['src_page']}"
    return href


def q_card(e, i, partial=False):
    """One question: stem, options, answer, solution, source."""
    qid = ("p" if partial else "q") + S.slug(e["key"])[:40] + str(i)
    yrs = "/".join(str(y) for y in e.get("years", []))
    out = [f'<article class="qc{" part" if partial else ""}" id="{qid}">']
    out.append('<div class="qh">'
               f'<span class="qn">Q{i}</span>'
               f'<span>{S.esc(yrs)}</span>')
    if e.get("src_qno"): out.append(f'<span>paper Q{e["src_qno"]}</span>')
    out.append("</div>")

    # Inline image from extracted PDF page
    img_href, img_exists = None, False
    p_name = e.get("src_paper")
    p_page = e.get("src_page")
    if p_name and p_page:
        fname = f"{p_name}-p{p_page}.jpg"
        import os as _os
        full = _os.path.join(SITE, "images", fname)
        if _os.path.exists(full):
            img_href = f"images/{fname}"
            img_exists = True
    if img_exists:
        if partial:
            out.append(f'<div class="qimg"><img src="{img_href}" ' +
                       'alt="Question page from PDF" loading="lazy" ' +
                       'style="max-width:100%;border:1px solid var(--rule);border-radius:4px;margin:.4rem 0">' +
                       '<p class="nosol" style="margin:.2rem 0 .4rem">' +
                       'This question contains a diagram — full question shown above from original PDF.</p></div>')
        else:
            out.append('<details style="margin:.3rem 0 .5rem">' +
                       '<summary style="font-family:system-ui,sans-serif;font-size:.8rem;' +
                       'color:var(--dim);cursor:pointer">View original page</summary>' +
                       f'<img src="{img_href}" alt="Question page from PDF" loading="lazy" ' +
                       'style="max-width:100%;border:1px solid var(--rule);border-radius:4px;margin:.3rem 0">' +
                       '</details>')

    out.append(f'<div class="stem">{S.esc(e["stem"])}</div>')

    ans = e.get("answer")
    opts = e.get("options") or []
    if opts:
        out.append('<ul class="opts">')
        for k, txt in opts:
            right = " right" if (ans and k == ans) else ""
            out.append(f'<li class="opt{right}" data-k="{k}">'
                       f'<span class="k">({k})</span>{S.esc(txt)}</li>')
        out.append("</ul>")

    out.append('<div class="qa">'
               '<button data-act="sol">Show solution</button>'
               '<button data-act="done">Mark done</button></div>')

    out.append('<div class="sol">')
    if ans:
        txt = dict(opts).get(ans, "")
        out.append(f'<div class="ans">Answer: ({ans}) {S.esc(txt)}</div>')
    if (e.get("solution") or "").strip():
        out.append(f"<pre>{S.esc(e['solution'].strip())}</pre>")
    elif not ans:
        out.append('<p class="nosol">Neither an answer key nor a worked solution survived the '
                   'extraction for this one &mdash; open the source page below.</p>')
    else:
        out.append('<p class="nosol">The source gives the answer but no working.</p>')
    if e.get("tip"):
        out.append(f'<div class="tip"><b>Quick tip.</b> {S.esc(e["tip"])}</div>')
    href = pdf_href(e)
    if href:
        out.append(f'<p class="src">Source: <a href="{href}">{S.esc(e["src_paper"])}'
                   + (f", page {e['src_page']}" if e.get("src_page") else "") + "</a>"
                   " &mdash; the PDF is typeset, this text is extracted.</p>")
    out.append("</div></article>")
    return "".join(out)


def concept_block(c):
    out = ['<div class="concept">', f'<div class="nm">{c.name}</div>', f"<p>{c.idea}</p>"]
    if c.formula: out.append(c.formula)
    if c.detail:  out.append(f"<p>{c.detail}</p>")
    if c.ex:
        q, s, a = c.ex
        out.append(f'<div class="ex"><div class="q">Example. {q}</div><div>{s}</div>'
                   f'<div class="a">Answer: {a}</div></div>')
    if c.trap: out.append(f'<p class="trap"><b>Trap.</b> {c.trap}</p>')
    out.append("</div>")
    return "".join(out)


def subject_page(subject, wt, chapters, bank):
    nice = S.NICE.get(subject, subject)
    by_ch = {r["chapter"]: r for r in wt["rows"]}
    have = dict(chapters)
    order = [r["chapter"] for r in wt["rows"]]
    qs = collections.defaultdict(list)
    for e in bank:
        if e["subject"] == subject and e["chapter"]:
            qs[e["chapter"]].append(e)
    for v in qs.values():
        v.sort(key=lambda e: (e["years"][0], e.get("src_qno") or 0))

    nq = sum(len(v) for v in qs.values())
    nfull = sum(1 for v in qs.values() for e in v if e.get("complete"))
    nsol = sum(1 for v in qs.values() for e in v if e.get("worked"))
    nconc = sum(len(c) for _, c in chapters)

    body = [f'<h1>BITSAT {nice}<span class="sub">Chapter-wise revision &mdash; '
            f'{len(order)} chapters, {nconc} concepts and all {nq} questions this subject '
            f'has been asked in the papers from 2022 to 2026, with their solutions.</span></h1>']

    body.append('<div class="chipbar">')
    for ch in order:
        body.append(f'<a class="chip" href="#{S.slug(ch)}">{S.esc(ch)} '
                    f'<b>{len(qs.get(ch, []))}</b></a>')
    body.append("</div>")

    body.append('<div class="tools">'
                '<input id="filter" type="search" placeholder="Filter the questions…">'
                '<button data-act="allsol">Reveal all solutions</button></div>')
    body.append(f'<p class="lede">Chapters are in order of weightage, heaviest first. '
                f'<b>{nfull}</b> of the {nq} questions came out of the PDFs with all four '
                f'options and an answer key, and {nsol} of those carry the worked solution too; '
                f'the remaining {nq - nfull} lost a formula or a diagram on the way out and are '
                f'collected at the foot of each chapter, still linked to their original page. '
                f'Your &ldquo;done&rdquo; marks are remembered in this browser.</p>')

    for ch in order:
        r = by_ch[ch]
        cs = have.get(ch, [])
        items = qs.get(ch, [])
        body.append(f'<section class="ch" id="{S.slug(ch)}">')
        core = ' <span class="tag core">high yield</span>' if r["expected"] >= 2 else ""
        hot = ' <span class="tag hot">rising</span>' if r["recent"] > max(2, r["base"]) else ""
        body.append(f'<h2>{S.esc(ch)}{core}{hot}</h2>')
        body.append(f'<p class="lede">{S.esc(r["unit"])} &middot; about '
                    f'<b>{r["expected"]:.1f}</b> of the {wt["size"]} questions a paper &middot; '
                    f'{len(cs)} concepts &middot; {len(items)} past questions</p>')
        if cs:
            body.append("<h3>Concepts</h3>")
            for c in cs: body.append(concept_block(c))
        full = [e for e in items if e.get("complete")]
        part = [e for e in items if not e.get("complete")]
        body.append(f"<h3>Questions from the papers ({len(full)})</h3>")
        if full:
            for i, e in enumerate(full, 1): body.append(q_card(e, i))
        else:
            body.append('<p class="empty">No question on this chapter came through '
                        'the extraction intact.</p>')
        if part:
            body.append(f'<details class="partial"><summary>{len(part)} more question'
                        f'{"" if len(part) == 1 else "s"} whose text did not fully survive '
                        f'the PDF &mdash; stem, options or answer key incomplete</summary>')
            body.append('<p class="lede">These are real questions from the papers, but '
                        'something was lost on the way out of the PDF &mdash; usually a '
                        'formula or a diagram that <code>pdftotext</code> cannot render. '
                        'The link on each opens the typeset page.</p>')
            for i, e in enumerate(part, 1): body.append(q_card(e, i, partial=True))
            body.append("</details>")
        body.append("</section>")

    script = S.REVISION_JS.replace("%KEY%", f"'bitsat-rev-{S.slug(subject)}-v1'")
    return S.page(f"BITSAT {nice} — Revision", PAGE[subject], "\n".join(body),
                  accent=S.ACCENT[subject],
                  foot="Concepts from <code>src/concepts_*.py</code>; questions and solutions "
                       "extracted from the papers in <code>Papers/</code>. "
                       "Rebuild with <code>python3 src/build_site.py</code>.",
                  script=script)


def index_page(wt_all, bank, counts):
    tot = sum(counts[s]["q"] for s in S.SUBJECTS)
    body = ['<h1>BITSAT revision<span class="sub">Everything the BITSAT papers from 2022 to 2026 '
            'have asked, sorted into the syllabus and explained &mdash; plus three mock papers '
            'built from them.</span></h1>']
    body.append('<div class="note"><b>Where this comes from.</b> BITS Pilani publishes no '
                'question paper and no answer key, so every BITSAT paper in existence is '
                'memory-based. These pages are built from 73 such papers &mdash; '
                f'<b>{tot} distinct questions</b> &mdash; collected in '
                '<code>Papers/</code>. Treat the content as indicative, and use the link on each '
                'question to check it against the original page.</div>')
    body.append("<h2>Revise by subject</h2>")
    body.append('<div class="grid">')
    for s in S.SUBJECTS:
        c = counts[s]
        a, tint = S.ACCENT[s]
        body.append(f'<a class="card" href="{PAGE[s]}" style="border-top:3px solid {a}">'
                    f'<div class="nm">{S.esc(S.NICE.get(s, s))}</div>'
                    f'<div class="mt">{c["ch"]} chapters &middot; {c["concepts"]} concepts '
                    f'&middot; {c["q"]} questions<br>{wt_all[s]["size"]} of the 130 questions '
                    f'in the paper</div></a>')
    body.append("</div>")
    body.append("<h2>Sit a paper</h2>")
    body.append('<div class="grid"><a class="card" href="mock-tests.html" '
                'style="border-top:3px solid #9a3a1e"><div class="nm">Three mock tests</div>'
                '<div class="mt">130 questions, 3 hours, +3 / &minus;1 &mdash; each question '
                'rebuilt from a real past BITSAT question so the concept is the one that was '
                'actually examined</div></a></div>')
    body.append("<h2>What the paper is made of</h2>")
    rows = ['<table><thead><tr><th>Subject</th><th class="n">Questions<br>in the paper</th>'
            '<th class="n">Chapters</th><th class="n">Concepts</th>'
            '<th class="n">Past questions<br>on this site</th></tr></thead><tbody>']
    for s in S.SUBJECTS:
        c = counts[s]
        rows.append(f'<tr><td><a href="{PAGE[s]}">{S.esc(S.NICE.get(s, s))}</a></td>'
                    f'<td class="n">{wt_all[s]["size"]}</td><td class="n">{c["ch"]}</td>'
                    f'<td class="n">{c["concepts"]}</td><td class="n">{c["q"]}</td></tr>')
    rows.append(f'<tr><td><b>Total</b></td><td class="n"><b>130</b></td>'
                f'<td class="n"><b>{sum(counts[s]["ch"] for s in S.SUBJECTS)}</b></td>'
                f'<td class="n"><b>{sum(counts[s]["concepts"] for s in S.SUBJECTS)}</b></td>'
                f'<td class="n"><b>{tot}</b></td></tr></tbody></table>')
    body.append("".join(rows))
    body.append('<p class="lede">The printable booklets and the weightage sheets are in '
                '<code>Revision/</code> and <code>Weightage/</code> beside this folder.</p>')
    return S.page("BITSAT revision", "index.html", "\n".join(body),
                  foot="Built by <code>src/build_site.py</code> from the papers in "
                       "<code>Papers/</code>. Nothing here is official.")


def main():
    os.makedirs(SITE, exist_ok=True)
    bank = json.load(open(os.path.join(HERE, "tagged.json")))
    wt_all, _ = W.main()
    counts = {}
    for s in S.SUBJECTS:
        chapters = K.load(s)
        page = subject_page(s, wt_all[s], chapters, bank)
        open(os.path.join(SITE, PAGE[s]), "w").write(page)
        counts[s] = dict(ch=len(chapters),
                         concepts=sum(len(c) for _, c in chapters),
                         q=sum(1 for e in bank if e["subject"] == s and e["chapter"]))
    open(os.path.join(SITE, "index.html"), "w").write(index_page(wt_all, bank, counts))
    return counts


if __name__ == "__main__":
    counts = main()
    for s, c in counts.items():
        print(f"  {s:<22} {c['ch']:>3} chapters {c['concepts']:>4} concepts {c['q']:>4} questions")
    print("wrote site/ (index + 5 subject pages)")
