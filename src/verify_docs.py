# -*- coding: utf-8 -*-
"""Check the ten generated documents against the data they claim to come from.

The documents are only worth anything if the numbers in them are the numbers the
papers give, so this re-derives rather than re-reads:

  * every chapter the papers examine appears in both documents for its subject
  * the expected-questions column really does sum to the section size
  * every "Asked in the papers" quotation is a question that is in the bank
  * every concept reaches the page, and the example count on the cover is right
  * the HTML's block tags balance, and no raw Python repr leaked into the page
  * where a PDF has been printed, it is A4, it has pages, and its text really is
    the booklet's - every chapter name has to come back out of it
"""
import os, re, sys, json, html, subprocess, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import concepts as K
import weightage as W

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.dirname(HERE)
SUBJECTS = ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning"]

def strip(h):
    h = re.sub(r"<style.*?</style>", " ", h, flags=re.S)
    h = re.sub(r"<[^>]+>", " ", h)
    return re.sub(r"\s+", " ", html.unescape(h))

def main():
    checks = 0; bad = []
    wt_all, wp = W.main()
    bad += wp; checks += 1
    bank = json.load(open(os.path.join(HERE, "tagged.json")))

    for s in SUBJECTS:
        bad += K.check(s); checks += 1
        chapters = K.load(s)
        wt = wt_all[s]
        wpath = os.path.join(OUT, "Weightage", f"BITSAT-{s}-Concepts-and-Weightage.html")
        bpath = os.path.join(OUT, "Revision",  f"BITSAT-{s}-Revision-Booklet.html")
        for p in (wpath, bpath):
            checks += 1
            if not os.path.exists(p): bad.append(f"missing {p}"); continue
        if not (os.path.exists(wpath) and os.path.exists(bpath)): continue
        W_html, B_html = open(wpath).read(), open(bpath).read()
        W_txt,  B_txt  = strip(W_html), strip(B_html)

        # 1. every examined chapter is in both documents
        for ch, cs in chapters:
            checks += 2
            if ch not in W_txt: bad.append(f"{s}: chapter '{ch}' missing from the weightage sheet")
            if ch not in B_txt: bad.append(f"{s}: chapter '{ch}' missing from the booklet")
            # 2. every concept name reaches the booklet
            for c in cs:
                checks += 1
                if strip(c.name) not in B_txt:
                    bad.append(f"{s}/{ch}: concept '{c.name}' not in the booklet")

        # 3. the expected column sums to the section size
        checks += 1
        got = sum(r["expected"] for r in wt["rows"])
        if abs(got - wt["size"]) > 1e-6:
            bad.append(f"{s}: expected column sums to {got:.3f}, not {wt['size']}")

        # 4. the counts printed on the booklet cover are the real ones
        checks += 1
        nconc = sum(len(c) for _, c in chapters)
        nex   = sum(1 for _, cs in chapters for c in cs if c.ex)
        want = f"{len(chapters)} chapters, {nconc} concepts, {nex} worked examples"
        if want not in B_txt:
            bad.append(f"{s}: booklet cover does not say '{want}'")

        # 5. every quoted past question is really in the bank
        # the quoted stem is truncated with an ellipsis, and a couple of the raw
        # stems contain one of their own, so drop ellipses from both sides
        norm = lambda t: re.sub(r"\s+", " ", t.replace("\u2026", "")).strip()
        stems = {norm(e["stem"])[:140] for e in bank if e["subject"] == s}
        # only the "Asked in the papers" lists, not the concept lists above them
        blocks = re.findall(r'<div class="asked">.*?</div>', W_html, re.S)
        quoted = [m for b in blocks
                  for m in re.findall(r"<li>(.*?) <i>\((\d{4}(?:/\d{4})*)\)</i></li>", b, re.S)]
        checks += 1
        if not quoted: bad.append(f"{s}: no past questions quoted in the weightage sheet")
        for q, _ in quoted:
            t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", q))).replace("…", "").strip()
            checks += 1
            if not any(t[:60] in st for st in stems):
                bad.append(f"{s}: quoted question not found in the bank: {t[:70]}")

        # 6. block tags balance, and nothing Pythonic leaked through
        for name, h in (("weightage", W_html), ("booklet", B_html)):
            for tag in ("div", "table", "tbody", "ol", "ul", "h2", "h3", "span"):
                checks += 1
                o = len(re.findall(r"<%s[ >]" % tag, h)); c = len(re.findall(r"</%s>" % tag, h))
                if o != c: bad.append(f"{s}/{name}: <{tag}> {o} open but {c} closed")
            checks += 1
            leak = re.search(r"Concept\(name=|&lt;span|None&lt;|\bNone\b(?= *</)", h)
            if leak: bad.append(f"{s}/{name}: raw Python leaked into the page near {leak.group(0)!r}")

    # ---- the printed PDFs, if they have been built
    for s in SUBJECTS:
        pdf = os.path.join(OUT, "Revision", f"BITSAT-{s}-Revision-Booklet.pdf")
        if not os.path.exists(pdf): continue
        info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
        checks += 1
        if "A4" not in info:
            sz = re.search(r"Page size:\s*(.+)", info)
            bad.append(f"{s}: booklet PDF is not A4 ({sz.group(1).strip() if sz else '?'})")
        n = int(re.search(r"Pages:\s*(\d+)", info).group(1))
        checks += 1
        if n < 4: bad.append(f"{s}: booklet PDF has only {n} pages")
        txt = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout
        flat = re.sub(r"\s+", " ", txt)
        for ch, _ in K.load(s):
            checks += 1
            # the chapter heading may wrap across a line break in the PDF text
            if re.sub(r"\s+", " ", strip(ch)) not in flat:
                bad.append(f"{s}: chapter '{ch}' did not come back out of the PDF")
        checks += 1
        if f"BITSAT {s.replace('-', ' ')}" not in flat:
            bad.append(f"{s}: the PDF does not carry its own title")

    return checks, bad

if __name__ == "__main__":
    checks, bad = main()
    print(f"{checks - len(bad)}/{checks} checks passed")
    for b in bad: print("   !!", b)
    sys.exit(1 if bad else 0)
