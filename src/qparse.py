# -*- coding: utf-8 -*-
"""Split one extracted question block into its parts.

The collegedunia PDFs are laid out as

    12. <question>            (sometimes with a [data] line)
    (A) ... (B) ... (C) ... (D) ...
    Correct Answer: (C) ...
    Solution: ...
    Quick Tip ...

but the option marker is any of "(A)", "(a)", "(1)", "A." or a run after
"Options:", the answer line is "Correct Answer", "Answer:" or "Ans.", and the
page number of the printed page is dropped in the middle of the text as a line of
its own.  What comes out is good enough to read; what it is not is typeset - a
stacked fraction arrives as three consecutive lines, so the solution is shown as
laid-out text and every question also carries a deep link to its page in the
source PDF, which is typeset properly.
"""
import re

OPT_PATS = [
    re.compile(r"(?m)^\s*\((?P<k>[A-Da-d])\)\s*"),
    re.compile(r"(?m)^\s*\((?P<k>[1-4])\)\s*"),
    re.compile(r"(?m)^\s*(?P<k>[A-D])[.)]\s+"),
]
ANS = re.compile(r"(?i)\b(?:correct\s+answer|answer|ans)\s*[:.\-]?\s*"
                 r"(?:\(\s*(?P<p>[A-Da-d1-4])\s*\)|\b(?P<q>[A-D])\b)")
SOL = re.compile(r"(?i)\bsolution\s*[:\-]")
TIP = re.compile(r"(?i)\bquick\s+tip\b")
PAGEJUNK = re.compile(r"(?m)^\s*(?:\d{1,3}|BITSAT \d{4}.*?|©\s*Collegedunia\.com|"
                      r"Page \d+ of \d+)\s*$")
LETTER = {"1": "A", "2": "B", "3": "C", "4": "D"}


def clean(t):
    t = PAGEJUNK.sub("", t)
    t = re.sub(r"BITSAT \d{4} Page \d+ of \d+", " ", t)
    t = re.sub(r"©\s*Collegedunia\.com", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def _options(body):
    """Return [(letter, text)] using whichever marker style gives four in order."""
    best = []
    for pat in OPT_PATS:
        hits = [(m.group("k"), m.start(), m.end()) for m in pat.finditer(body)]
        want = ["A", "B", "C", "D"]
        seq = []
        for k, s, e in hits:
            L = LETTER.get(k, k.upper())
            if len(seq) < 4 and L == want[len(seq)]:
                seq.append((L, s, e))
        if len(seq) > len(best):
            best = seq
    if len(best) < 2:
        return [], None
    out = []
    for i, (L, s, e) in enumerate(best):
        end = best[i + 1][1] if i + 1 < len(best) else len(body)
        out.append((L, re.sub(r"\s+", " ", body[e:end]).strip()))
    return out, best[0][1]


def parse(block):
    """-> dict(stem, options, answer, solution, tip) ; any part may be None/[]"""
    t = clean(block)
    t = re.sub(r"^\s*\d{1,3}[.)]\s*", "", t)
    t = re.sub(r"(?i)^\s*question\s+\d{1,3}\s*", "", t)

    msol = SOL.search(t)
    mtip = TIP.search(t)
    mans = ANS.search(t)
    # the answer line sits before the solution; the tip after it
    head_end = min([m.start() for m in (mans, msol, mtip) if m] or [len(t)])
    head = t[:head_end]

    opts, opt_start = _options(head)
    stem = head[:opt_start] if opt_start is not None else head
    stem = re.sub(r"\s+", " ", stem).strip()

    answer = None
    if mans:
        a = mans.group("p") or mans.group("q")
        answer = LETTER.get(a, a.upper() if a else None)

    solution = tip = None
    if msol:
        end = mtip.start() if (mtip and mtip.start() > msol.end()) else len(t)
        solution = t[msol.end():end].strip()
    if mtip:
        tip = t[mtip.end():].strip()
    if solution:
        solution = re.sub(r"\n{3,}", "\n\n", solution).strip()
    if tip:
        tip = re.sub(r"\s+", " ", tip).strip()

    return dict(stem=stem, options=opts, answer=answer, solution=solution, tip=tip)
