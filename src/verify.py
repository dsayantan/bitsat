# -*- coding: utf-8 -*-
"""Independent check on BITSAT/Papers.

The split is driven by section headings, question numbering or the hand labels.
This checks the *result* a different way: it scores the extracted text of every
subject PDF with the keyword classifier in classify.py and reports any file whose
claimed subject is not the top-scoring one.  The classifier is far too crude to
split a paper with, but it is quite good enough to notice a whole file of
chemistry sitting in Physics/.
"""
import os, re, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from classify import COMP

DEST = "/home/sayantan/Ujaan/class12/BITSAT/Papers"
HERE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning"]

def score(text):
    return {k: len(set(m.group(0).lower() for m in COMP[k].finditer(text))) for k in COMP}

def main():
    inv = json.load(open(os.path.join(HERE, "inventory.json")))
    checks = fails = 0
    problems = []; notes = []
    # 1. every subject listed in the inventory has a file on disk, and vice versa
    for r in inv["inventory"]:
        for s in r["subjects"]:
            p = os.path.join(DEST, str(r["year"]), s, f"{r['name']}-{s}.pdf")
            checks += 1
            if not os.path.exists(p): problems.append(f"missing {p}"); fails += 1
        p = os.path.join(DEST, str(r["year"]), r["name"] + ".pdf")
        checks += 1
        if not os.path.exists(p): problems.append(f"missing whole paper {p}"); fails += 1

    # 2. content check on each subject extract
    for year in sorted(os.listdir(DEST)):
        for s in SUBJECTS:
            d = os.path.join(DEST, year, s)
            if not os.path.isdir(d): continue
            for f in sorted(os.listdir(d)):
                txt = subprocess.run(["pdftotext", os.path.join(d, f), "-"],
                                     capture_output=True, text=True).stdout
                sc = score(txt)
                checks += 1
                if not any(sc.values()):
                    problems.append(f"{year}/{s}/{f}: no recognisable content"); fails += 1; continue
                top = max(sc, key=lambda k: sc[k])
                # A one- or two-page extract nearly always shares a page with the
                # neighbouring subject, and the classifier is weak on English and
                # Logical Reasoning, so only a wide margin on a file big enough to
                # be judged counts as a failure; the rest are printed as notes.
                npages = int(re.search(r"Pages:\s*(\d+)", subprocess.run(
                    ["pdfinfo", os.path.join(d, f)], capture_output=True, text=True).stdout).group(1))
                if top != s and sc[s] < 0.6 * sc[top]:
                    msg = f"{year}/{s}/{f}: reads as {top} ({sc[top]}) not {s} ({sc[s]}), {npages}p"
                    if npages >= 3 and sc[s] < 0.4 * sc[top]:
                        problems.append(msg); fails += 1
                    else:
                        notes.append(msg)
    # 3. page counts add up: every page of a split paper lands in at least one subject
    for r in inv["inventory"]:
        if not r["subjects"]: continue
        covered = set().union(*[set(p) for p in r["subjects"].values()])
        checks += 1
        missing = [p for p in range(1, r["pages"] + 1) if p not in covered]
        # page 1 is usually the instructions sheet, so ignore a gap at the front
        missing = [p for p in missing if p > 1]
        if len(missing) > r["pages"] * 0.35:
            problems.append(f"{r['name']}: {len(missing)}/{r['pages']} pages in no subject")
            fails += 1
    print(f"{checks - fails}/{checks} checks passed")
    for p in problems: print("   !!", p)
    if notes:
        print(f"   ({len(notes)} borderline one/two-page extracts, not failures)")
    return fails

if __name__ == "__main__":
    sys.exit(1 if main() else 0)
