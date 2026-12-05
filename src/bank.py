# -*- coding: utf-8 -*-
"""Extract the questions of every paper in Papers/ into one bank.

Two things this has to get right.

**One file per paper.**  The same paper is published in more than one version -
2022 exists three times, and every 2025/2026 shift ships a -Questions and a
-Solutions file holding the same questions.  Counting them all would trebly
weight 2022.  So the papers are grouped by (year, date, shift) and the version
from which the most questions can be read is the canonical one; the rest are
recorded as `also_in` and not counted again.

**Questions are numbered per section, not per paper.**  In the 2024 paper the
numbering restarts at 1 under each heading, so a single greedy 1,2,3,... chain
over the whole file runs up Physics to 90 and then jumps straight into the
Mathematics section at 91, skipping Chemistry entirely.  Where a file has
headings, each section is therefore scanned on its own.
"""
import os, re, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qsplit import flatten, QPATS, SECPAT, NORM, INSTR
from qparse import parse
from labels2025 import LABELS, SUB, OVERRIDE
import organize as O

HERE = os.path.dirname(os.path.abspath(__file__))
RAW  = os.path.join(HERE, "raw")

FRAGMENT = re.compile(r"^(substituting|simplifying|applying|using|since|therefore|thus|hence|"
                      r"from equation|now solve|step \d|the conservation|this equation shows|"
                      r"for a spherical|outside the shell|combine|given,|let |"
                      r"calculate \w+ energy \(|state \w+ energy \(|sum for|"
                      r"actual reading|observed reading|zero error|centripetal \(|"
                      r"the expression [a-z] \+ [a-z] represents|given [μu] ?= ?[\d.])", re.I)
STEPPY = re.compile(r"step \d\s*:", re.I)
# a numbered step of a worked balancing/derivation, not a question
FRAGMENT2 = re.compile(r"^(balance (all|hydrogen|oxygen|the)|multiply both sides|add the two|divide (both|equation))", re.I)

def stem(text):
    t = re.sub(r"\s+", " ", text).strip()
    t = re.sub(r"^\d+[.)]\s*", "", t)
    t = re.sub(r"^Question\s+\d+\s*", "", t, flags=re.I)
    for pat in (r"\(A\)\s", r"\(a\)\s", r"\(1\)\s", r"\bOptions:\s", r"A\.\s\S",
                r"\bA\)\s", r"\ba\)\s", r"Correct Answer", r"\bSolution:"):
        m = re.search(pat, t)
        if m and m.start() > 25: t = t[:m.start()]
    t = re.sub(r"BITSAT \d{4} Page \d+ of \d+.*?Collegedunia\.com", " ", t)
    t = re.sub(r"©\s*Collegedunia\.com", " ", t)
    return re.sub(r"\s+", " ", t).strip()

def key(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())[:70]

def _chain(flat, lo, hi):
    """Longest run of question numbers inside flat[lo:hi].

    The run is scored by how many of its items are NOT boilerplate, so the
    numbered list in the General Instructions loses to the questions.  A run is
    allowed to start at any number, because when a paper numbers straight through
    its sections the second section starts at 31 or 41, not at 1."""
    best, bestscore = [], -1
    for _, pat in QPATS:
        hits = [(int(m.group(1)), m.start()) for m in pat.finditer(flat)
                if lo <= m.start() < hi]
        for i in range(len(hits)):
            chain = [hits[i]]; last = hits[i][0]
            for n, pos in hits[i + 1:]:
                if last < n <= last + 3: chain.append((n, pos)); last = n
            if len(chain) < 2: continue
            score = sum(1 for n, pos in chain
                        if not INSTR.search(flat[pos:pos + 200])
                        and not FRAGMENT.search(flat[pos:pos + 200]))
            if score > bestscore or (score == bestscore and len(chain) > len(best)):
                best, bestscore = chain, score
    return best

def read(path, fname):
    """[(subject-or-None, number, text, first page)] for one PDF."""
    flat, npages, page_at = flatten(path)
    secs = sorted([dict(sub=NORM[re.sub(r"\s+", " ", m.group(1).upper())], pos=m.start())
                   for m in SECPAT.finditer(flat)], key=lambda s: s["pos"])
    for page, sub in O.MISSING_HEADERS.get(fname, []):
        secs.append(dict(sub=sub, pos=next((p for p in [len(flat)] if False), 0) or
                         min((m.start() for m in re.finditer(r"\f", flat)), default=0)))
    spans = []
    if len(secs) >= 2:
        for i, s in enumerate(secs):
            end = secs[i + 1]["pos"] if i + 1 < len(secs) else len(flat)
            spans.append((s["sub"], s["pos"], end))
    else:
        spans = [(None, 0, len(flat))]
    out = []
    for sub, lo, hi in spans:
        ch = _chain(flat, lo, hi)
        for i, (n, pos) in enumerate(ch):
            end = ch[i + 1][1] if i + 1 < len(ch) else hi
            out.append((sub, n, flat[pos:end], page_at(pos)))
    return out

def hand_labels(qs, k):
    """Subjects for a 2025 shift paper, from the hand-labelled table."""
    table = LABELS.get(k)
    if not table: return None
    res = []; i = 0; prev = None; hits = 0
    for _, _, text, _pg in qs:
        t = re.sub(r"\s+", " ", text).lower()
        sub = None
        for j in range(i, min(i + 3, len(table))):
            code, frag = table[j]
            if re.sub(r"\s+", " ", frag).lower() in t:
                sub = SUB[code]; i = j + 1; hits += 1; break
        if sub is None: sub = prev
        else: prev = sub
        res.append(sub)
    return res if hits >= len(table) * 0.6 else None

R130 = [(1, 30, "Physics"), (31, 60, "Chemistry"), (61, 70, "English-Proficiency"),
        (71, 90, "Logical-Reasoning"), (91, 130, "Mathematics")]

def main():
    inv = json.load(open(os.path.join(HERE, "inventory.json")))["inventory"]
    # group the versions of one paper together
    groups = collections.defaultdict(list)
    for r in inv:
        # "Full-Paper" files are versions of the one whole-year reconstruction,
        # whatever shift number the publisher happened to put on them
        k = (r["year"], None, None) if "Full-Paper" in r["name"] else (r["year"], r["date"], r["shift"])
        groups[k].append(r)

    bank = {}
    papers = []
    for gkey, rs in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1] or "", kv[0][2] or 0)):
        year, date, shift = gkey
        parsed = []
        for r in rs:
            qs = [(s, n, t, pg)
                  for s, n, t, pg in read(os.path.join(RAW, r["original"]), r["original"])
                  if len(stem(t)) >= 25 and not FRAGMENT.search(stem(t)) and not STEPPY.search(stem(t))
                  and not FRAGMENT2.search(stem(t))]
            parsed.append((r, qs))
        # the version the most questions can be read from is the one that counts
        canon, cqs = max(parsed, key=lambda p: len(p[1]))
        papers.append(dict(name=canon["name"], year=year, date=date, shift=shift,
                           questions=len(cqs), complete=(len(cqs) >= 100),
                           also_in=[x["name"] for x, _ in parsed if x["name"] != canon["name"]]))
        # but EVERY version is parsed, because for most shifts the file with the
        # most questions is the questions-only one and the worked solutions are
        # in the other.  Identical questions merge on their key, and the fullest
        # occurrence is the one published.
        for r, qs in parsed:
          labs = None
          if r["method"] == "hand-2025":
            mo, dy = (int(date.split("-")[1]), int(date.split("-")[2])) if date else (None, None)
            labs = hand_labels(qs, (mo, dy, shift))
          subs = []
          for i, (sec, n, t, pg) in enumerate(qs):
            s = sec
            if s is None and labs: s = labs[i]
            if s is None and r["method"] == "q1-130-order":
                s = next((x for lo, hi, x in R130 if lo <= n <= hi), None)
            subs.append(s)
          for (sec, n, t, pg), s in zip(qs, subs):
              st = stem(t); k = key(st)
              if len(k) < 20: continue
              e = bank.setdefault(k, dict(stem=st, subjects=[], papers=[], years=set(),
                                          seen=[], groups=set()))
              e["groups"].add(gkey)
              if len(st) > len(e["stem"]): e["stem"] = st
              if s: e["subjects"].append(s)
              e["papers"].append(r["name"]); e["years"].add(year)
              d = parse(t)
              d.update(paper=r["name"], page=pg, qno=n, year=year)
              e["seen"].append(d)

    # the same question reappearing in a later shift differs by a stray space, so
    # collapse near-identical stems within a year as well
    def _merge(buckets, bar, min_tokens):
        toks = {k: set(re.findall(r"[a-z]{3,}", bank[k]["stem"].lower())) for k in bank}
        out = {}
        for ks in buckets:
            ks = [k for k in ks if k in bank]
            for i, a in enumerate(ks):
                if a in out: continue
                for b in ks[i + 1:]:
                    if b in out: continue
                    ta, tb = toks[a], toks[b]
                    if not ta or not tb: continue
                    if len(ta) < min_tokens or len(tb) < min_tokens: continue
                    if len(ta & tb) / len(ta | tb) >= bar and \
                       abs(len(bank[a]["stem"]) - len(bank[b]["stem"])) < 200:
                        out[b] = a
        return out

    def _apply(m):
        for b, a in m.items():
            if b not in bank or a not in bank: continue
            if len(bank[b]["stem"]) > len(bank[a]["stem"]): bank[a]["stem"] = bank[b]["stem"]
            bank[a]["subjects"] += bank[b]["subjects"]
            bank[a]["papers"]   += bank[b]["papers"]
            bank[a]["years"]    |= bank[b]["years"]
            bank[a]["seen"]     += bank[b]["seen"]
            bank[a]["groups"]   |= bank[b]["groups"]
            del bank[b]

    # a shift ships the same questions in a -Questions and a -Solutions file, and
    # the two extractions differ by a stray space or a dropped symbol.  Inside one
    # shift a lower bar is safe; across papers it is not, because two years really
    # do set "the angles of depression from a 50 m" and "from a 60 m" building.
    bygroup = collections.defaultdict(list)
    for k, e in bank.items():
        for g in e["groups"]: bygroup[g].append(k)
    _apply(_merge(list(bygroup.values()), 0.55, 5))

    byyear = collections.defaultdict(list)
    for k, e in bank.items(): byyear[min(e["years"])].append(k)
    merged = _merge(list(byyear.values()), 0.72, 8)
    _apply(merged)

    def score(d):
        """the version of a question worth publishing: four options, a marked
        answer and the longest worked solution"""
        return (len(d["options"]) >= 4, d["answer"] is not None,
                len(d["solution"] or ""), len(d["stem"]))

    out = []
    for k, e in bank.items():
        c = collections.Counter(e["subjects"]).most_common(1)
        best = max(e["seen"], key=score) if e["seen"] else {}
        out.append(dict(key=k, stem=e["stem"], subject=c[0][0] if c else None,
                        years=sorted(e["years"]), papers=sorted(set(e["papers"])),
                        options=best.get("options") or [],
                        answer=best.get("answer"),
                        solution=best.get("solution"),
                        tip=best.get("tip"),
                        src_paper=best.get("paper"), src_page=best.get("page"),
                        src_qno=best.get("qno"), src_year=best.get("year")))
    out.sort(key=lambda e: (e["subject"] or "zz", e["years"][0], e["stem"]))
    json.dump(out, open(os.path.join(HERE, "bank.json"), "w"), indent=1)
    json.dump(papers, open(os.path.join(HERE, "papers.json"), "w"), indent=1)
    return out, papers

if __name__ == "__main__":
    out, papers = main()
    print(f"{len(out)} distinct questions from {len(papers)} papers "
          f"({sum(1 for p in papers if p['complete'])} complete)")
    c = collections.Counter(e["subject"] for e in out)
    for s, n in c.most_common(): print(f"  {str(s):<22} {n}")
    print(" by year:", dict(sorted(collections.Counter(y for e in out for y in e['years']).items())))
    for p in papers:
        if p["complete"]: print(f"  COMPLETE {p['name']:<45} {p['questions']} q")
