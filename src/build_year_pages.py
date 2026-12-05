#!/usr/bin/env python3
"""Build year-wise pages: site/papers.html and site/year-<Y>.html for 2022-2026.

Usage: python3 src/build_year_pages.py
"""
import os, sys, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = os.path.join(ROOT, "site")
IMAGES_DIR = os.path.join(SITE, "images")

sys.path.insert(0, HERE)
import site_lib as S

YEARS = [2022, 2023, 2024, 2025, 2026]

with open(os.path.join(HERE, "tagged.json")) as f:
    all_qs = json.load(f)

with open(os.path.join(HERE, "papers.json")) as f:
    all_papers = json.load(f)


def image_path(e):
    """Return (img_href, exists) for a question's source page."""
    p = e.get("src_paper")
    pg = e.get("src_page")
    if not (p and pg):
        return None, False
    fname = f"{p}-p{pg}.jpg"
    full = os.path.join(IMAGES_DIR, fname)
    return f"images/{fname}", os.path.exists(full)


def pdf_href(e):
    """Path to source PDF from site/ directory."""
    p = e.get("src_paper")
    y = e.get("src_year") or (e.get("years") or [None])[0]
    if not (p and y):
        return None
    href = f"../Papers/{y}/{p}.pdf"
    if e.get("src_page"):
        href += f"#page={e['src_page']}"
    return href


def q_card_year(e, i):
    """Question card with optional inline image, used in year pages."""
    qid = "yq" + S.slug(e["key"])[:40] + str(i)
    yrs = "/".join(str(y) for y in (e.get("years") or []))
    img_href, img_exists = image_path(e)
    complete = e.get("complete", True)

    out = [f'<article class="qc{" part" if not complete else ""}" id="{qid}">']
    out.append('<div class="qh">'
               f'<span class="qn">Q{i}</span>'
               f'<span>{S.esc(yrs)}</span>')
    if e.get("src_qno"):
        out.append(f'<span>paper Q{e["src_qno"]}</span>')
    ch = e.get("chapter") or ""
    if ch:
        out.append(f'<span class="tag">{S.esc(ch)}</span>')
    out.append("</div>")

    # Image display
    if img_exists:
        if not complete:
            # Incomplete: show image prominently
            out.append(f'<div class="qimg"><img src="{S.esc(img_href)}" '
                       f'alt="Question page from PDF" loading="lazy" '
                       f'style="max-width:100%;border:1px solid var(--rule);border-radius:4px;margin:.4rem 0">'
                       f'<p class="nosol" style="margin:.2rem 0 .4rem">'
                       f'This question contains a diagram &mdash; full question shown above from original PDF.</p>'
                       f'</div>')
        else:
            # Complete: collapsible thumbnail
            out.append(f'<details style="margin:.3rem 0 .5rem">'
                       f'<summary style="font-family:system-ui,sans-serif;font-size:.8rem;'
                       f'color:var(--dim);cursor:pointer">View original page</summary>'
                       f'<img src="{S.esc(img_href)}" alt="Question page from PDF" loading="lazy" '
                       f'style="max-width:100%;border:1px solid var(--rule);border-radius:4px;margin:.3rem 0">'
                       f'</details>')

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
        out.append('<p class="nosol">Answer key not available &mdash; see original PDF.</p>')
    else:
        out.append('<p class="nosol">The source gives the answer but no working.</p>')
    if e.get("tip"):
        out.append(f'<div class="tip"><b>Quick tip.</b> {S.esc(e["tip"])}</div>')
    href = pdf_href(e)
    if href:
        out.append(f'<p class="src">Source: <a href="{href}">{S.esc(e["src_paper"])}'
                   + (f", page {e['src_page']}" if e.get("src_page") else "")
                   + "</a></p>")
    out.append("</div></article>")
    return "".join(out)


def build_year_page(year, qs_this_year, papers_this_year):
    """Build site/year-<year>.html."""
    # Group by subject then chapter
    by_subj = collections.OrderedDict()
    for subj in S.SUBJECTS:
        chaps = collections.defaultdict(list)
        for q in qs_this_year:
            if q["subject"] == subj:
                ch = q.get("chapter") or "Uncategorised"
                chaps[ch].append(q)
        if chaps:
            by_subj[subj] = chaps

    # Unique papers for download links
    unique_papers = {}
    for q in qs_this_year:
        p = q.get("src_paper")
        y = q.get("src_year") or year
        if p and p not in unique_papers:
            path = f"../Papers/{y}/{p}.pdf"
            unique_papers[p] = path

    nq = len(qs_this_year)
    nsol = sum(1 for q in qs_this_year if q.get("worked") or q.get("answer"))

    body = [f'<h1>BITSAT {year}<span class="sub">'
            f'{nq} questions from papers sat in {year} &mdash; '
            f'by subject and chapter, with solutions.</span></h1>']

    # Download links
    body.append('<div class="note"><b>Download papers for this year.</b> ')
    links = []
    for paper_name in sorted(unique_papers):
        label = paper_name.replace(f"BITSAT-{year}-", "").replace("-", " ")
        links.append(f'<a href="{unique_papers[paper_name]}">{S.esc(label)}</a>')
    body.append(" &middot; ".join(links))
    body.append("</div>")

    # Chip bar: subject anchors
    body.append('<div class="chipbar">')
    for subj in by_subj:
        nice = S.NICE.get(subj, subj)
        cnt = sum(len(v) for v in by_subj[subj].values())
        body.append(f'<a class="chip" href="#{S.slug(subj)}">{S.esc(nice)} <b>{cnt}</b></a>')
    body.append("</div>")

    body.append('<div class="tools">'
                '<input id="filter" type="search" placeholder="Filter questions…">'
                '<button data-act="allsol">Reveal all solutions</button></div>')

    # Questions by subject → chapter
    for subj, chaps in by_subj.items():
        nice = S.NICE.get(subj, subj)
        a, _ = S.ACCENT[subj]
        body.append(f'<section class="ch" id="{S.slug(subj)}">')
        body.append(f'<h2 style="border-color:{a}">{S.esc(nice)}</h2>')
        for ch in sorted(chaps):
            items = chaps[ch]
            body.append(f'<h3>{S.esc(ch)}</h3>')
            for i, q in enumerate(items, 1):
                body.append(q_card_year(q, i))
        body.append("</section>")

    script = S.REVISION_JS.replace("%KEY%", f"'bitsat-year-{year}-v1'")
    return S.page(
        f"BITSAT {year} — Papers and Questions",
        "papers.html",
        "\n".join(body),
        foot=f"All questions from BITSAT {year} papers. "
             "Rebuild with <code>python3 src/build_year_pages.py</code>.",
        script=script,
    )


def build_papers_page(by_year, all_papers):
    """Build site/papers.html — overview of all years."""
    total = sum(len(v) for v in by_year.values())

    body = ['<h1>BITSAT Papers<span class="sub">Year-wise overview of papers and questions '
            '&mdash; download PDFs or browse all questions from a given year.</span></h1>']

    body.append('<div class="grid">')
    for year in YEARS:
        qs = by_year.get(year, [])
        body.append(f'<a class="card" href="year-{year}.html">'
                    f'<div class="nm">{year}</div>'
                    f'<div class="mt">{len(qs)} questions in the bank<br>'
                    f'Click to browse all questions and solutions</div></a>')
    body.append("</div>")

    # Papers table
    body.append("<h2>All papers</h2>")
    body.append('<table><thead><tr>'
                '<th>Year</th><th>Paper</th><th>Date</th><th>Shift</th>'
                '<th class="n">Questions</th><th>Download</th>'
                '</tr></thead><tbody>')

    for p in sorted(all_papers, key=lambda x: (x["year"], x.get("date") or "", x.get("shift") or 0)):
        y = p["year"]
        pdf = f"../Papers/{y}/{p['name']}.pdf"
        date = p.get("date") or "—"
        shift = str(p.get("shift")) if p.get("shift") else "—"
        label = p["name"].replace(f"BITSAT-{y}-", "").replace("-", " ")
        complete_tag = "" if p.get("complete") else ' <span class="tag">partial</span>'
        body.append(f'<tr><td>{y}</td><td>{S.esc(label)}{complete_tag}</td>'
                    f'<td>{S.esc(date)}</td><td>{S.esc(shift)}</td>'
                    f'<td class="n">{p["questions"]}</td>'
                    f'<td><a href="{pdf}" download>PDF ↓</a></td></tr>')
    body.append("</tbody></table>")

    return S.page(
        "BITSAT Papers — All Years",
        "papers.html",
        "\n".join(body),
        foot="Papers collected from public BITSAT memory-based reconstructions. "
             "Rebuild with <code>python3 src/build_year_pages.py</code>.",
    )


def main():
    # Bucket questions by their primary year
    by_year = collections.defaultdict(list)
    for q in all_qs:
        # Use first listed year as primary
        years = q.get("years") or []
        y = q.get("src_year") or (years[0] if years else None)
        if y:
            by_year[int(y)].append(q)

    # Build year pages
    for year in YEARS:
        qs = by_year.get(year, [])
        html = build_year_page(year, qs, [p for p in all_papers if p["year"] == year])
        out = os.path.join(SITE, f"year-{year}.html")
        with open(out, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"  year-{year}.html  ({len(qs)} questions)")

    # Build papers overview
    html = build_papers_page(by_year, all_papers)
    out = os.path.join(SITE, "papers.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  papers.html  ({sum(len(v) for v in by_year.values())} total questions)")


if __name__ == "__main__":
    main()
