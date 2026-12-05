# -*- coding: utf-8 -*-
"""Check the mock papers before they are built.

The one that matters is the value check: every question that carries a `chk`
lambda has its answer recomputed from first principles, the first option (the
one authored as correct) is parsed back into a number, and the two must agree.
An answer key nobody re-derived is worth nothing.

The rest guard the shape: the right number of questions per subject per paper,
every chapter a real syllabus chapter, no stem repeated inside a paper or across
the three, no solution naming an option by letter (the options are rotated at
build time, so a letter reference is always wrong), and a key that is not stacked
on one letter.
"""
import os, re, sys, html, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mock_kit import SHAPE, rotate
from topics import CHAPTERS

HERE = os.path.dirname(os.path.abspath(__file__))
MODULES = {"Physics": "mock_phys", "Chemistry": "mock_chem", "Mathematics": "mock_math",
           "English-Proficiency": "mock_engl", "Logical-Reasoning": "mock_lr"}
VALID = {c for _, _, c, _ in CHAPTERS}
LETTER_REF = re.compile(r"(?i)option\s*\(?[A-D]\)?|\bchoice\s*\(?[A-D]\)?|"
                        r"\balternative\s*\(?[A-D]\)?|answer is \(?[A-D]\)")


def load(subject):
    try:
        return __import__(MODULES[subject]).TESTS
    except ImportError:
        return None


def to_number(text):
    """Parse the leading numeric value out of an option, or None.

    Handles '4.8 &times; 10<sup>&minus;6</sup> N/m', '&minus;13.6 eV', '1/4',
    '5.6 km/s', '40&radic;3 m', '&radic;57', '2 + &radic;3' and 'x = &minus;1'."""
    t = html.unescape(re.sub(r"<[^>]+>", "^", text))      # <sup>..</sup> -> ^..
    t = (t.replace("−", "-").replace("×", "x").replace("–", "-")
           .replace(",", " "))
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^[a-zA-Z]\s*=\s*", "", t)          # 'x = -1' -> '-1'
    t = re.sub(r"^\s*\+", "", t)
    # radicals: '40\u221a3', '\u221a57', '2 + \u221a3', '\u221a3/2'
    m = re.match(r"^(-?\d*(?:\.\d+)?)\s*\u221a\s*(\d+(?:\.\d+)?)\s*(?:/\s*(\d+))?\b", t)
    if m:
        lead = float(m.group(1)) if m.group(1) not in ("", "-") else (-1.0 if m.group(1) == "-" else 1.0)
        val = lead * float(m.group(2)) ** 0.5
        return val / float(m.group(3)) if m.group(3) else val
    m = re.match(r"^(-?\d+(?:\.\d+)?)\s*([+-])\s*(\d*(?:\.\d+)?)\s*\u221a\s*(\d+)$", t)
    if m:
        lead = float(m.group(3)) if m.group(3) else 1.0
        r = lead * float(m.group(4)) ** 0.5
        return float(m.group(1)) + (r if m.group(2) == "+" else -r)
    m = re.match(r"^\s*\^?(-?\d+(?:\.\d+)?)\s*x\s*10\s*\^\s*(-?\d+)", t)
    if m:
        return float(m.group(1)) * 10 ** int(m.group(2))
    m = re.match(r"^\s*\^?(-?\d+(?:\.\d+)?)\s*/\s*(\d+(?:\.\d+)?)", t)
    if m and float(m.group(2)):
        return float(m.group(1)) / float(m.group(2))
    m = re.match(r"^\s*\^?(-?\d+(?:\.\d+)?)", t)
    return float(m.group(1)) if m else None


def main():
    checks = 0; bad = []
    want = dict(SHAPE)
    all_stems = collections.defaultdict(list)
    letters = collections.Counter()
    nchk = 0

    for subject, n_per in SHAPE:
        tests = load(subject)
        checks += 1
        if tests is None:
            bad.append(f"{subject}: no mock module yet"); continue
        checks += 1
        if len(tests) != 3:
            bad.append(f"{subject}: {len(tests)} papers, need 3")
        for ti, t in enumerate(tests, 1):
            checks += 1
            if len(t) != n_per:
                bad.append(f"{subject} paper {ti}: {len(t)} questions, need {n_per}")
            seen = set()
            for q in t:
                checks += 1
                if q.ch not in VALID:
                    bad.append(f"{subject} P{ti}: '{q.ch}' is not a syllabus chapter")
                k = re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", q.stem).lower())[:60]
                checks += 1
                if k in seen: bad.append(f"{subject} P{ti}: stem repeated inside the paper: {q.stem[:50]}")
                seen.add(k)
                all_stems[k].append(f"{subject} P{ti}")
                checks += 1
                m = LETTER_REF.search(re.sub(r"<[^>]+>", "", q.sol))
                if m: bad.append(f"{subject} P{ti}: solution names an option by letter "
                                 f"({m.group(0)!r}) - the options are rotated at build time")
                checks += 1
                if not q.src: bad.append(f"{subject} P{ti}: no source question recorded for "
                                         f"{q.stem[:45]}")
                _, letter = rotate(q, 0)
                letters[letter] += 1
                if q.chk:
                    nchk += 1; checks += 1
                    want_v = q.chk()
                    got = to_number(q.opts[0])
                    if got is None:
                        bad.append(f"{subject} P{ti}: cannot parse a number out of the correct "
                                   f"option {q.opts[0][:40]!r}")
                    elif abs(got - want_v) > 2e-2 * max(1e-9, abs(want_v)):
                        bad.append(f"{subject} P{ti}: {q.stem[:45]}… recomputes to {want_v:g} "
                                   f"but the correct option reads {got:g}")

    for k, where in all_stems.items():
        if len(where) > 1:
            checks += 1
            bad.append(f"a stem appears in more than one paper: {', '.join(where)}")

    tot = sum(letters.values())
    if tot:
        checks += 1
        top = letters.most_common(1)[0]
        if top[1] > 0.35 * tot:
            bad.append(f"the key is stacked on {top[0]}: {top[1]} of {tot}")
    return checks, bad, letters, nchk


if __name__ == "__main__":
    checks, bad, letters, nchk = main()
    print(f"{checks - len(bad)}/{checks} checks passed  "
          f"({nchk} answers recomputed from first principles)")
    print("  key spread:", dict(sorted(letters.items())))
    for b in bad: print("   !!", b)
    sys.exit(1 if bad else 0)
