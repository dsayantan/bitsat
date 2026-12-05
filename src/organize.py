# -*- coding: utf-8 -*-
"""Arrange the downloaded BITSAT papers under BITSAT/Papers/<year>/<Subject>/.

    python3 organize.py [--dry-run]

Three ways a paper is split into subjects, tried in this order; the one used is
recorded in inventory.json as "method":

  hand-2025        labels2025.LABELS - every question in the 2025 memory-based
                   shift papers read and labelled by hand, because those PDFs
                   carry no section headings and do not group by subject.
  section-headers  the PDF prints PHYSICS / CHEMISTRY / MATHEMATICS ... on a
                   line of its own; each subject gets the pages from its heading
                   up to the next one.
  q1-130-order     the paper numbers straight through 1..130, so the official
                   BITSAT order applies: 1-30 Physics, 31-60 Chemistry,
                   61-70 English Proficiency, 71-90 Logical Reasoning,
                   91-130 Mathematics.
  unsplit          none of the above could be trusted - the whole paper is still
                   in the year folder, it just has no subject extract.

A page that carries the last question of one subject and the first of the next
appears in BOTH subject files.  Nothing is dropped; a few boundary pages are
duplicated.
"""
import os, re, sys, json, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qsplit import questions
from labels2025 import LABELS, SUB, OVERRIDE

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = "/home/sayantan/Ujaan/class12/BITSAT"
RAW  = os.path.join(HERE, "raw")
SUBJECTS = ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning"]
MONN = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}
RANGES_130 = [(1,30,"Physics"), (31,60,"Chemistry"), (61,70,"English-Proficiency"),
              (71,90,"Logical-Reasoning"), (91,130,"Mathematics")]
# pdftotext reports these as damaged (missing fonts / blank pages); do not split them
DAMAGED = {
  "BITSAT_2024_CD_Question_Paper_with_Solution_a148248bbc928d544692a81260a967ae.pdf",
  "BITSAT2023_solution_final_Question_Paper_with_Solution_e962a6e0a507a9887630f3bf49a867fc.pdf",
}

# collegedunia left a section heading out.  Found by verify.py: the whole tail of
# the file reads as a different subject from the heading it was filed under.
# file -> [(page the missing section starts on, subject)]
MISSING_HEADERS = {
  # no MATHEMATICS heading; the maths block is Q9-Q12
  "BITSAT_2026_May_27_Shift_2_Question_Paper_125abb0a384de63086caded11051422d.pdf":
      [(3, "Mathematics")],
  "BITSAT_2026_May_27_Shift_2_Question_Paper_With_Solution_064828d46fa26ec9c642cb9e3519932b.pdf":
      [(11, "Mathematics")],
}

norm = lambda s: re.sub(r"\s+", " ", s)

# ------------------------------------------------------------------ splitters

def by_headers(r, fname=""):
    secs = sorted(r["secs"], key=lambda s: s["pos"])
    for page, sub in MISSING_HEADERS.get(fname, []):
        secs.append(dict(sub=sub, page=page, pos=10**9 + page))
        secs.sort(key=lambda s: s["page"])
    if len(secs) < 2: return None
    out = {}
    for i, s in enumerate(secs):
        end = secs[i + 1]["page"] if i + 1 < len(secs) else r["npages"]
        out.setdefault(s["sub"], set()).update(range(s["page"], end + 1))
    return out

def by_130(r):
    qs = r["qs"]
    if not qs or qs[0]["n"] != 1 or qs[-1]["n"] < 120: return None
    out = {}
    for q in qs:
        for lo, hi, s in RANGES_130:
            if lo <= q["n"] <= hi:
                out.setdefault(s, set()).update(range(q["page"], q["endpage"] + 1))
    return out or None

def by_hand(r, key):
    table = LABELS.get(key)
    if not table: return None
    out = {}; i = 0; prev = None; hits = 0
    for q in r["qs"]:
        t = norm(q["text"]).lower()
        sub = None
        for j in range(i, min(i + 3, len(table))):
            code, frag = table[j]
            if norm(frag).lower() in t:
                sub = SUB[code]; i = j + 1; hits += 1; break
        if sub is None: sub = prev          # continuation of the previous question
        else: prev = sub
        if sub: out.setdefault(sub, set()).update(range(q["page"], q["endpage"] + 1))
    if hits < len(table) * 0.6: return None
    return out

def split(f, r, m):
    if f in DAMAGED: return None, "unsplit-damaged"
    for fn, name in ((lambda: by_hand(r, (m["month"], m["day"], m["shift"])), "hand-2025"),
                     (lambda: by_headers(r, f), "section-headers"),
                     (lambda: by_130(r), "q1-130-order")):
        out = fn()
        if out: return out, name
    return None, "unsplit"

def clean_name(m):
    p = ["BITSAT", str(m["year"])]
    if m["day"]: p += [MONN[m["month"]], f"{m['day']:02d}"]
    if m["shift"]: p += ["Shift", str(m["shift"])]
    if not m["day"]: p += ["Full-Paper"]
    p += ["Solutions" if m["withsol"] else "Questions"]
    return "-".join(p)

# ----------------------------------------------------------------------- main

def main(dry=False):
    from pypdf import PdfReader, PdfWriter
    rows = json.load(open(os.path.join(HERE, "meta.json")))
    arts = json.load(open(os.path.join(HERE, "cd_articles.json")))
    src_of = {p.rsplit("/", 1)[-1]: a for a, ps in arts.items() for p in ps}
    url_of = {p.rsplit("/", 1)[-1]: p for ps in arts.values() for p in ps}

    for m in rows:
        m.update(OVERRIDE.get(m["file"], {}))
        if m["shift"] is None:
            mm = re.search(r"shift-(\d)", src_of.get(m["file"], ""))
            if mm: m["shift"] = int(mm.group(1))

    groups = {}
    for m in sorted(rows, key=lambda m: -os.path.getsize(os.path.join(RAW, m["file"]))):
        groups.setdefault(m["th"], []).append(m)
    keep    = [v[0] for v in groups.values()]
    dropped = [(x["file"], v[0]["file"]) for v in groups.values() for x in v[1:]]

    order = lambda m: (m["year"], m["month"] or 0, m["day"] or 0, m["shift"] or 0, m["withsol"])
    used = {}
    for m in sorted(keep, key=order):
        b = clean_name(m); used[b] = used.get(b, 0) + 1
        m["name"] = b if used[b] == 1 else f"{b}-v{used[b]}"

    inventory = []
    for m in sorted(keep, key=order):
        src  = os.path.join(RAW, m["file"])
        ydir = os.path.join(DEST, "Papers", str(m["year"]))
        r = questions(src)
        bysub, method = split(m["file"], r, m)
        bysub = {s: p for s, p in (bysub or {}).items() if s in SUBJECTS}
        inventory.append(dict(
            year=m["year"], name=m["name"], pages=m["pages"],
            date=(f"{m['year']}-{m['month']:02d}-{m['day']:02d}" if m["day"] else None),
            shift=m["shift"], solutions=m["withsol"], questions=len(r["qs"]),
            method=method, article=src_of.get(m["file"], ""), url=url_of.get(m["file"], ""),
            original=m["file"],
            subjects={s: sorted(p) for s, p in sorted(bysub.items())}))
        if dry: continue
        os.makedirs(ydir, exist_ok=True)
        shutil.copy2(src, os.path.join(ydir, m["name"] + ".pdf"))
        for s, pages in bysub.items():
            sdir = os.path.join(ydir, s); os.makedirs(sdir, exist_ok=True)
            try:
                rd = PdfReader(src); w = PdfWriter()
                for p in sorted(pages):
                    if 1 <= p <= len(rd.pages): w.add_page(rd.pages[p - 1])
                if not len(w.pages): continue
                with open(os.path.join(sdir, f"{m['name']}-{s}.pdf"), "wb") as fh: w.write(fh)
            except Exception as e:
                print("  !! split failed", m["name"], s, e)

    json.dump(dict(inventory=inventory, duplicates=dropped),
              open(os.path.join(HERE, "inventory.json"), "w"), indent=1)
    return inventory, dropped

def check(inventory):
    """Refuse a layout that has obviously gone wrong."""
    bad = []
    for r in inventory:
        if r["method"] == "q1-130-order" and len(r["subjects"]) != 5:
            bad.append(f"{r['name']}: 1..130 paper split into {len(r['subjects'])} subjects")
        if r["method"] == "section-headers" and not r["subjects"]:
            bad.append(f"{r['name']}: headers found but no pages assigned")
        for s, pages in r["subjects"].items():
            if max(pages) > r["pages"]:
                bad.append(f"{r['name']}/{s}: page {max(pages)} > {r['pages']}")
    return bad

if __name__ == "__main__":
    inv, dup = main("--dry-run" in sys.argv)
    from collections import Counter
    for r in inv:
        subs = ", ".join(f"{s.split('-')[0]}:{len(p)}" for s, p in r["subjects"].items())
        print(f"  {r['name']:<42} {r['pages']:>4}p q{r['questions']:<4} {r['method']:<17} {subs}")
    print("\npapers:", len(inv), " duplicate files dropped:", len(dup))
    print(Counter(r["method"] for r in inv))
    bad = check(inv)
    print("CHECK:", "all clear" if not bad else "")
    for b in bad: print("   !!", b)
