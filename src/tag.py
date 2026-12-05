# -*- coding: utf-8 -*-
"""Put every question in bank.json into a syllabus chapter.

The rules in topics.py are tried in order within the question's own subject.
Anything they miss, or that was tagged wrong when the output was read through,
is fixed by hand in overrides.py (keyed on the question's bank key).
"""
import os, re, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from topics import CHAPTERS, UNITS

HERE = os.path.dirname(os.path.abspath(__file__))
from overrides import SUBJECT, CHAPTER as HAND, EXCLUDE

def _norm(p):
    return re.sub(r"[^a-z0-9]", "", p.lower())

SUBJECT = {_norm(k): v for k, v in SUBJECT.items()}
HAND    = {_norm(k): v for k, v in HAND.items()}
EXCLUDE = {_norm(k) for k in EXCLUDE}

def _lookup(table, k):
    """longest matching prefix wins, so a specific key beats a general one"""
    best = None
    for p, v in table.items():
        if k.startswith(p) and (best is None or len(p) > len(best[0])): best = (p, v)
    return best[1] if best else None

RULES = collections.defaultdict(list)
for s, u, c, rx in CHAPTERS:
    RULES[s].append((u, c, re.compile(rx, re.I)))

def tag(subject, stem):
    for u, c, rx in RULES.get(subject, []):
        if rx.search(stem): return u, c
    return None, None

def main():
    bank = json.load(open(os.path.join(HERE, "bank.json")))
    out = []
    for e in bank:
        k = e["key"]
        if any(k.startswith(p) for p in EXCLUDE):
            e["unit"] = e["chapter"] = None; e["by"] = "excluded"; out.append(e); continue
        e["subject"] = _lookup(SUBJECT, k) or e["subject"]
        fix = _lookup(HAND, k)
        if fix:
            e["unit"], e["chapter"], e["by"] = fix[0], fix[1], "hand"
        else:
            u, c = tag(e["subject"], e["stem"])
            e["unit"], e["chapter"], e["by"] = u, c, "rule" if c else "none"
        # how much of the question actually survived the PDF.  A solution of a
        # few characters is the word "Solution:" and a rule, not working.
        def _inf(t): return len(re.sub(r"[^A-Za-z0-9]", "", t or ""))
        if _inf(e.get("solution")) < 25: e["solution"] = None
        if _inf(e.get("tip")) < 15: e["tip"] = None
        o = e.get("options") or []
        e["complete"] = bool(len(o) == 4 and all(_inf(t) >= 1 for _, t in o) and e.get("answer"))
        e["worked"] = bool(e.get("solution"))

        # a question from an unsplit paper has no subject from the split; the unit
        # it was hand-labelled with determines it
        if e["unit"]:
            for subj, units in UNITS.items():
                if e["unit"] in units: e["subject"] = subj; break
        out.append(e)
    json.dump(out, open(os.path.join(HERE, "tagged.json"), "w"), indent=1)
    return out

if __name__ == "__main__":
    bank = main()
    n = len(bank)
    untagged = [e for e in bank if not e["chapter"] and e["by"] != "excluded"]
    excl = [e for e in bank if e["by"] == "excluded"]
    print(f"{n - len(untagged) - len(excl)}/{n} tagged "
          f"({len(untagged)} untagged, {len(excl)} excluded - stem lost)")
    import collections as _c
    print(" by:", dict(_c.Counter(e["by"] for e in bank)))
    done = [e for e in bank if e["chapter"]]
    print(f" complete (4 options + answer): {sum(1 for e in done if e['complete'])}"
          f" of {len(done)};  with worked solution: {sum(1 for e in done if e['worked'])}")
    for s in ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning", None]:
        rs = [e for e in bank if e["subject"] == s]
        if not rs: continue
        miss = sum(1 for e in rs if not e["chapter"] and e["by"] != "excluded")
        print(f"  {str(s):<22} {len(rs):>4}   untagged {miss}")
