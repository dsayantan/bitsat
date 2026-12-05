# -*- coding: utf-8 -*-
"""All the concept data, gathered by subject.

A subject's concepts live in one or more concepts_<subject>*.py modules; this is
the only place that knows which.  check() ties the content to the papers: every
chapter the past papers actually examine must have concepts written for it, and
no concept list may invent a chapter the taxonomy does not have.
"""
import os, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import concept_kit

HERE = os.path.dirname(os.path.abspath(__file__))

MODULES = {
 "Physics":            ["concepts_phys_a", "concepts_phys_b"],
 "Chemistry":          ["concepts_chem_a", "concepts_chem_b"],
 "Mathematics":        ["concepts_math_a", "concepts_math_b"],
 "English-Proficiency":["concepts_engl"],
 "Logical-Reasoning":  ["concepts_lr"],
}

def load(subject):
    out = []
    for m in MODULES[subject]:
        try:
            mod = __import__(m)
        except ImportError:
            continue
        out += mod.CHAPTERS
    return out

def examined_chapters(subject):
    bank = json.load(open(os.path.join(HERE, "tagged.json")))
    return {e["chapter"] for e in bank if e["subject"] == subject and e["chapter"]}

def check(subject):
    return concept_kit.check(load(subject), subject, examined_chapters(subject))

def asked(subject, chapter, n=3):
    """A few of the real questions from that chapter, longest first - they are
    what the concept list is answerable to."""
    bank = json.load(open(os.path.join(HERE, "tagged.json")))
    rs = [e for e in bank if e["subject"] == subject and e["chapter"] == chapter]
    rs.sort(key=lambda e: -len(e["stem"]))
    import html as _h
    out = []
    for e in rs[:n]:
        yrs = "/".join(str(y) for y in e["years"])
        # escape first, then add our own ellipsis, or it gets escaped too
        stem = _h.escape(e["stem"][:190], quote=False)
        out.append((stem + ("\u2026" if len(e["stem"]) > 190 else ""), yrs))
    return out

if __name__ == "__main__":
    tot = 0
    for s in MODULES:
        chs = load(s)
        n = sum(len(c) for _, c in chs)
        tot += n
        print(f"{s:<22} {len(chs):>3} chapters {n:>4} concepts")
        for p in check(s): print("   !!", p)
    print("total concepts:", tot)
