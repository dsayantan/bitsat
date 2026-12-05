# -*- coding: utf-8 -*-
"""Chapter weightage, computed from the papers rather than asserted.

Two different things are counted, because the sources are not alike.

BASE - the sources that enumerate a whole section, so the share of a chapter
inside a subject is unbiased:
  * the 2022 paper (130 questions, all five sections)
  * the 2023 paper (130 questions, all five sections)
  * the 2024 collegedunia bank - 90 Physics + 90 Chemistry + 120 Mathematics,
    which is exactly the 3 : 3 : 4 ratio of the real Part I : II : IV, i.e.
    three papers' worth of those three subjects.  It has no English or Logical
    Reasoning, so those two subjects rest on 2022 + 2023 alone.

RECENT - the 2025 and 2026 shift papers.  These are memory-based samples of
20-odd questions a shift, so they are NOT proportional and cannot be used for
weightage.  They are reported separately, as a read on what is being asked now.

Expected-questions-per-paper is the BASE share scaled to the fixed section size:
Physics 30, Chemistry 30, Mathematics 40, English Proficiency 10,
Logical Reasoning 20.
"""
import os, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from topics import UNITS

HERE = os.path.dirname(os.path.abspath(__file__))
SECTION_SIZE = {"Physics": 30, "Chemistry": 30, "Mathematics": 40,
                "English-Proficiency": 10, "Logical-Reasoning": 20}
BASE_PAPERS = {"BITSAT-2022-Full-Paper-Solutions",
               "BITSAT-2023-Full-Paper-Solutions-v2",
               "BITSAT-2023-Shift-1-Full-Paper-Solutions",
               "BITSAT-2024-Full-Paper-Questions"}

def load():
    return json.load(open(os.path.join(HERE, "tagged.json")))

def split(bank):
    base, recent = [], []
    for e in bank:
        if not e["chapter"]: continue
        (base if set(e["papers"]) & BASE_PAPERS else recent).append(e)
    return base, recent

def table(subject, base, recent):
    """[(unit, chapter, base_n, share, expected, recent_n)] ordered by weight."""
    b = [e for e in base if e["subject"] == subject]
    r = [e for e in recent if e["subject"] == subject]
    cb = collections.Counter((e["unit"], e["chapter"]) for e in b)
    cr = collections.Counter((e["unit"], e["chapter"]) for e in r)
    tot, size = sum(cb.values()), SECTION_SIZE[subject]
    rows = []
    for k in set(cb) | set(cr):
        n = cb.get(k, 0)
        rows.append(dict(unit=k[0], chapter=k[1], base=n,
                         share=(n / tot if tot else 0.0),
                         expected=(n / tot * size if tot else 0.0),
                         recent=cr.get(k, 0)))
    rows.sort(key=lambda x: (-x["base"], -x["recent"], x["chapter"]))
    return rows, tot, len(r), size

def by_unit(rows):
    u = collections.OrderedDict()
    for r in rows:
        d = u.setdefault(r["unit"], dict(unit=r["unit"], base=0, expected=0.0, recent=0, chapters=[]))
        d["base"] += r["base"]; d["expected"] += r["expected"]; d["recent"] += r["recent"]
        d["chapters"].append(r)
    return sorted(u.values(), key=lambda d: -d["expected"])

def check(subject, rows, tot, size):
    """The arithmetic has to add up, or the document is decoration."""
    bad = []
    if abs(sum(r["expected"] for r in rows) - size) > 1e-6 and tot:
        bad.append(f"{subject}: expected questions sum to {sum(r['expected'] for r in rows):.3f}, not {size}")
    if tot and abs(sum(r["share"] for r in rows) - 1.0) > 1e-9:
        bad.append(f"{subject}: shares sum to {sum(r['share'] for r in rows):.6f}")
    known = set(UNITS[subject])
    for r in rows:
        if r["unit"] not in known:
            bad.append(f"{subject}: '{r['unit']}' is not a syllabus unit")
    return bad

def main():
    bank = load(); base, recent = split(bank)
    out = {}
    problems = []
    for s in SECTION_SIZE:
        rows, tot, nrec, size = table(s, base, recent)
        problems += check(s, rows, tot, size)
        out[s] = dict(rows=rows, base_total=tot, recent_total=nrec, size=size,
                      units=by_unit(rows))
    json.dump(out, open(os.path.join(HERE, "weightage.json"), "w"), indent=1)
    return out, problems

if __name__ == "__main__":
    out, problems = main()
    for s, d in out.items():
        print(f"\n### {s}  base {d['base_total']} q -> {d['size']}/paper, recent sample {d['recent_total']}")
        for u in d["units"]:
            print(f"  {u['expected']:5.2f}  {u['unit']}")
            for c in u["chapters"]:
                print(f"        {c['expected']:5.2f}  {c['chapter']:<48} base {c['base']:>3}  recent {c['recent']:>3}")
    print("\nCHECK:", "all clear" if not problems else "")
    for p in problems: print("  !!", p)
