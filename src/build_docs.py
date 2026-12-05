# -*- coding: utf-8 -*-
"""Build the two documents for each subject.

  Weightage/BITSAT-<Subject>-Concepts-and-Weightage.html
      what to learn, chapter by chapter, with how much of the paper each chapter
      has actually been worth

  Revision/BITSAT-<Subject>-Revision-Booklet.html
      the same concepts explained, each with a worked example

Run: python3 build_docs.py [Subject ...]      (no argument builds all five)
"""
import os, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_lib as D
import concepts as K
import weightage as W

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.dirname(HERE)
SUBJECTS = ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning"]
NICE = {"English-Proficiency": "English Proficiency", "Logical-Reasoning": "Logical Reasoning"}

BASIS = """<p>The weightage here is <b>counted from the papers in <code>Papers/</code></b>, not quoted
from anywhere. Two different things are counted, because the sources are not alike.</p>
<ul>
<li><b>Base</b> &mdash; the sources that enumerate a whole section, so a chapter's share
inside its subject is unbiased: the <b>2022</b> paper (130 questions), the <b>2023</b> paper
(130 questions) and the <b>2024</b> collegedunia bank, which is 90 Physics + 90 Chemistry +
120 Mathematics &mdash; exactly the 3 : 3 : 4 ratio of the real Part&nbsp;I : II : IV, i.e. three
papers&rsquo; worth of those three subjects. It carries no English or Logical Reasoning, so
those two rest on 2022 + 2023 alone.</li>
<li><b>Recent</b> &mdash; the 2025 and 2026 shift papers. These are memory-based samples of
about twenty questions a shift, so they are <b>not proportional</b> and cannot be used to
compute weightage. They are shown separately as a read on what is being asked now.</li>
</ul>
<p><b>Expected</b> is the base share scaled to the fixed section size, so the column adds up to
the number of questions that section really carries.</p>"""

CAVEAT = """<div class="note warnbox"><b>Read the small numbers carefully.</b>
A chapter resting on two or three questions in the base is a weak estimate &mdash; treat
anything under <b>1.0 expected</b> as &ldquo;one question some years, none in others&rdquo;
rather than as a precise figure. And every BITSAT paper in existence is memory-based
(BITS Pilani publishes none), so the whole table is an estimate built on reconstructions.</div>"""


def weightage_doc(subject, wt, chapters):
    nice = NICE.get(subject, subject)
    by_ch = {c["chapter"]: c for c in wt["rows"]}
    body = [f'<p class="lede">Every chapter of the BITSAT {nice} syllabus that the past papers '
            f'actually examine, what to learn in it, and how much of the paper it has been worth. '
            f'Section size: <b>{wt["size"]} questions</b> of 130.</p>']
    body.append("<h2>Where the numbers come from</h2>")
    body.append(BASIS)
    body.append(CAVEAT)

    # ---- unit table
    body.append("<h2>Weightage by syllabus unit</h2>")
    mx = max((u["expected"] for u in wt["units"]), default=1) or 1
    rows = ['<table><thead><tr><th>Unit</th><th class="n">Expected<br>per paper</th>'
            '<th class="n">Share</th><th></th><th class="n">Base</th>'
            '<th class="n">2025&ndash;26<br>sample</th></tr></thead><tbody>']
    for un in wt["units"]:
        share = un["expected"] / wt["size"] if wt["size"] else 0
        rows.append(f'<tr class="unit"><td>{D.esc(un["unit"])}</td>'
                    f'<td class="n">{un["expected"]:.1f}</td>'
                    f'<td class="n">{share*100:.1f}%</td>'
                    f'<td>{D.bar(un["expected"]/mx, 90)}</td>'
                    f'<td class="n">{un["base"]}</td><td class="n">{un["recent"]}</td></tr>')
    rows.append(f'<tr><td><b>Total</b></td><td class="n"><b>{wt["size"]:.1f}</b></td>'
                f'<td class="n"><b>100%</b></td><td></td>'
                f'<td class="n"><b>{wt["base_total"]}</b></td>'
                f'<td class="n"><b>{wt["recent_total"]}</b></td></tr>')
    rows.append("</tbody></table>")
    body.append("".join(rows))

    # ---- chapter table
    body.append("<h2>Weightage by chapter</h2>")
    mxc = max((r["expected"] for r in wt["rows"]), default=1) or 1
    rows = ['<table><thead><tr><th>Chapter</th><th>Unit</th><th class="n">Expected</th>'
            '<th></th><th class="n">Base</th><th class="n">Recent</th></tr></thead><tbody>']
    for r in wt["rows"]:
        rows.append(f'<tr><td><a href="#{D.slug(r["chapter"])}">{D.esc(r["chapter"])}</a></td>'
                    f'<td style="color:var(--dim);font-size:.85em">{D.esc(r["unit"])}</td>'
                    f'<td class="n">{r["expected"]:.2f}</td>'
                    f'<td>{D.bar(r["expected"]/mxc, 70)}</td>'
                    f'<td class="n">{r["base"]}</td><td class="n">{r["recent"]}</td></tr>')
    rows.append("</tbody></table>")
    body.append("".join(rows))

    # ---- the concepts
    body.append("<h2>What to learn, chapter by chapter</h2>")
    body.append('<p class="lede">Chapters are in descending order of weight. '
                'Under each, the concepts to know; after them, real questions from the papers '
                'in <code>Papers/</code> so you can see what the chapter is actually asked to do.</p>')
    order = [r["chapter"] for r in wt["rows"]]
    have = dict(chapters)
    for ch in order:
        cs = have.get(ch)
        if not cs: continue
        r = by_ch[ch]
        hot = ' <span class="tag hot">rising</span>' if r["recent"] > max(2, r["base"]) else ""
        core = ' <span class="tag core">high yield</span>' if r["expected"] >= 2 else ""
        body.append(f'<h3 id="{D.slug(ch)}">{D.esc(ch)}{core}{hot}</h3>')
        body.append(f'<p class="lede chlede">{D.esc(r["unit"])} &middot; about '
                    f'<b>{r["expected"]:.1f}</b> question{"" if abs(r["expected"]-1)<0.5 else "s"} '
                    f'per paper &middot; {r["base"]} in the base, {r["recent"]} in the 2025&ndash;26 sample '
                    f'&middot; {len(cs)} concepts</p>')
        body.append("<ol>")
        for c in cs:
            body.append(f'<li><b>{c.name}</b> &mdash; {c.idea}</li>')
        body.append("</ol>")
        ex = K.asked(subject, ch)
        if ex:
            body.append('<div class="asked"><b>Asked in the papers:</b><ul>')
            for stem, yrs in ex:
                body.append(f"<li>{stem} <i>({yrs})</i></li>")
            body.append("</ul></div>")

    return D.page(f"BITSAT {nice} — Concepts and Weightage",
                  "Counted from the BITSAT papers in Papers/, 2022&ndash;2026. "
                  "Generated by src/build_docs.py &mdash; do not edit by hand.",
                  "\n".join(body),
                  "Built from src/weightage.py and the concept modules in src/. "
                  "Rebuild with <code>python3 build_docs.py</code>.")


def booklet_doc(subject, wt, chapters):
    nice = NICE.get(subject, subject)
    by_ch = {c["chapter"]: c for c in wt["rows"]}
    order = [r["chapter"] for r in wt["rows"]]
    have = dict(chapters)
    nconc = sum(len(c) for _, c in chapters)
    nex = sum(1 for _, cs in chapters for c in cs if c.ex)

    body = [f'<p class="lede">Every concept the BITSAT {nice} paper actually tests, '
            f'explained and then shown working on an example. '
            f'<b>{len(chapters)} chapters, {nconc} concepts, {nex} worked examples.</b> '
            f'Chapters are ordered by weightage, heaviest first, so reading top to bottom '
            f'is reading in order of return.</p>']
    body.append('<div class="note">The companion sheet '
                f'<b>BITSAT-{subject}-Concepts-and-Weightage.html</b> has the same chapters with '
                'the numbers behind that ordering, and real past questions for each.</div>')
    body.append("<h2>Contents</h2><div class='toc'>")
    for ch in order:
        if ch in have:
            r = by_ch[ch]
            body.append(f'<div><a href="#b-{D.slug(ch)}">{D.esc(ch)}</a> '
                        f'<span style="color:var(--dim)">{r["expected"]:.1f}</span></div>')
    body.append("</div>")

    for ch in order:
        cs = have.get(ch)
        if not cs: continue
        r = by_ch[ch]
        body.append(f'<h2 class="ch" id="b-{D.slug(ch)}">{D.esc(ch)}</h2>')
        body.append(f'<p class="lede chlede">{D.esc(r["unit"])} &middot; '
                    f'about <b>{r["expected"]:.1f}</b> of the {wt["size"]} questions</p>')
        for c in cs:
            body.append('<div class="concept">')
            body.append(f'<div class="name">{c.name}</div>')
            body.append(f'<p class="idea">{c.idea}</p>')
            if c.formula: body.append(c.formula)
            if c.detail:  body.append(f"<p>{c.detail}</p>")
            if c.ex:
                q, s, a = c.ex
                body.append('<div class="ex">'
                            f'<div class="q">Example. {q}</div>'
                            f'<div class="s">{s}</div>'
                            f'<div class="a">Answer: {a}</div></div>')
            if c.trap:
                body.append(f'<p class="trap"><b>Trap.</b> {c.trap}</p>')
            body.append("</div>")

    return D.page(f"BITSAT {nice} — Revision Booklet",
                  "Concept, explanation, worked example. Ordered by how much of the paper "
                  "each chapter has been worth. Generated by src/build_docs.py.",
                  "\n".join(body),
                  "Concepts in src/concepts_*.py, weightage in src/weightage.py. "
                  "Rebuild with <code>python3 build_docs.py</code>.")


def build(subject, wt_all):
    chapters = K.load(subject)
    if not chapters: return None
    problems = K.check(subject)
    wt = wt_all[subject]
    for d, doc in (("Weightage", weightage_doc(subject, wt, chapters)),
                   ("Revision",  booklet_doc(subject, wt, chapters))):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
        name = (f"BITSAT-{subject}-Concepts-and-Weightage.html" if d == "Weightage"
                else f"BITSAT-{subject}-Revision-Booklet.html")
        open(os.path.join(OUT, d, name), "w").write(doc)
    return problems


if __name__ == "__main__":
    wt_all, wp = W.main()
    want = [a for a in sys.argv[1:] if not a.startswith("-")] or SUBJECTS
    allp = list(wp)
    for s in want:
        p = build(s, wt_all)
        if p is None:
            print(f"{s:<22} no concepts yet - skipped"); continue
        chs = K.load(s)
        print(f"{s:<22} {len(chs):>3} chapters {sum(len(c) for _, c in chs):>4} concepts  written")
        allp += p
    print("\nCHECK:", "all clear" if not allp else "")
    for p in allp: print("  !!", p)
