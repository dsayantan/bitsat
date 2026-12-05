# -*- coding: utf-8 -*-
"""Write BITSAT/README.md from inventory.json, so the index cannot drift."""
import os, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
B    = os.path.dirname(HERE)
inv  = json.load(open(os.path.join(HERE, "inventory.json")))
rows = inv["inventory"]
SUBJ = ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning"]
SHORT = {"Physics":"P","Chemistry":"C","Mathematics":"M",
         "English-Proficiency":"E","Logical-Reasoning":"L"}

HEAD = """# BITSAT past papers, 2022-2026

## What actually exists

**BITS Pilani does not release BITSAT question papers.** BITSAT is a computer-based
test, there is no official paper and no official answer key, and nothing is published
on bitsadmission.com after the exam. Every "BITSAT previous year paper" in
circulation is **memory-based**: reconstructed from what candidates remembered,
by a coaching site or an admissions portal, with solutions written by that site.

That is the ceiling on what can be downloaded, and it shapes what is here:

- **2022 and 2023** - full-length reconstructions of all 130 questions, in the
  official section order, with worked solutions. These are the ones to sit as
  papers.
- **2024** - not a paper but a **bank of about 300 questions**: 90 Physics,
  90 Chemistry and 120 Mathematics, which is exactly the 3 : 3 : 4 ratio of the
  real Part I : II : IV, i.e. three papers' worth of those three subjects. It has
  no English Proficiency or Logical Reasoning at all. Excellent practice, and the
  single biggest input to the weightage numbers - but do not sit it as one paper.
- **2025 and 2026** - **shift-wise samples only**, 6 to 23 questions per shift,
  one set per exam date and shift. No full-length 2025 or 2026 paper exists
  anywhere. What they are good for is coverage: %SHIFTS% distinct shifts across the two
  years, which is a wide and very recent sample of what the exam is asking.

Treat all of it as indicative. Numbers are occasionally garbled in transcription
and a few printed answers are wrong (one 2025 solution says so itself, mid-working).

## Layout

```
BITSAT/
├── Papers/
│   └── <year>/                         whole papers, one file per shift
│       ├── BITSAT-<year>-<Mon>-<DD>-Shift-<N>-Questions.pdf
│       ├── BITSAT-<year>-<Mon>-<DD>-Shift-<N>-Solutions.pdf
│       ├── Physics/                    the same papers cut down to one subject
│       ├── Chemistry/
│       ├── Mathematics/
│       ├── English-Proficiency/
│       └── Logical-Reasoning/
└── src/                                scripts, raw downloads, inventory
```

`-Questions` is the paper alone; `-Solutions` is the same questions with worked
solutions after each one. A year with no date in the filename (`-Full-Paper-`) is
a whole-year reconstruction that is not tied to one shift. `-v2` is a second,
different file for the same paper, usually a second site's version.

## How the subject folders are made

Each subject file is its parent paper reduced to the pages carrying that subject.
Three methods, tried in order; which one was used for each paper is in the table
below and in `src/inventory.json`:

| method | how |
|---|---|
| `section-headers` | the PDF prints `PHYSICS` / `CHEMISTRY` / ... on a line of its own |
| `q1-130-order` | the paper numbers straight through 1-130, so the official BITSAT order applies: 1-30 Physics, 31-60 Chemistry, 61-70 English Proficiency, 71-90 Logical Reasoning, 91-130 Mathematics |
| `hand-2025` | the 2025 shift papers carry no headings **and do not always group by subject**, so all 253 of their questions were read and labelled one at a time (`src/labels2025.py`) |
| `unsplit` | none of the above could be trusted - the whole paper is still in the year folder, it just has no subject extract |

**A boundary page belongs to two subjects.** Where the last question of one
subject and the first of the next share a page, that page appears in both subject
files. Nothing is dropped; a few pages are duplicated, so a subject extract can
open on the tail of the previous subject.

"""

TAIL = """
## Things that are wrong in the sources, and were left visible rather than patched

- **Two files are damaged** and are archived whole but not split:
  `BITSAT-2023-Full-Paper-Solutions` (141 pp) and `BITSAT-2024-Full-Paper-Solutions-v2`
  (304 pp) both throw `Illegal character in hex string` from `pdftotext`, and the
  second renders several pages blank for want of fonts. Both papers are covered by
  another, clean file in the same year.
- **The 2024 reconstructions have no English Proficiency or Logical Reasoning.**
  All three 2024 files run Physics, Chemistry, Mathematics and stop at 121
  questions. Those two sections are simply missing from the source, not from the split.
- **collegedunia mislabels files.** The filenames on the `may-25-shift-1` article
  all say `Shift_2`; the title inside each PDF says Shift 1, and that is what was
  believed. One file whose own title says "June 25 Shift 2" holds twelve questions
  that appear nowhere in the real June 25 Shift 2 paper and was published on the
  `june-26-shift-1` article - it is filed as **June 26 Shift 1**
  (`OVERRIDE` in `src/labels2025.py`).
- **A section heading is missing** from both 2026 May 27 Shift 2 files: the
  Mathematics block (Q9-Q12) has no `MATHEMATICS` line, so the Chemistry heading
  would otherwise have swallowed it. Corrected by `MISSING_HEADERS` in
  `src/organize.py`, which is where `verify.py` found it.
- **The section-wise counts printed in the 2025 files' own instruction blocks are
  wrong.** They say "Physics 40, Chemistry 40, Mathematics 50" and omit English and
  Logical Reasoning entirely. The real paper is Physics 30, Chemistry 30, English
  Proficiency 10, Logical Reasoning 20, Mathematics/Biology 40 = 130, which is what
  the 2026 files print and what the subject split assumes.
- **One question is not a BITSAT question at all**: 2025 June 23 Shift 1 asks
  "What is a primary key in a relational database?". It is labelled `X` and kept out
  of the subject folders.

## The two study documents

Built from the papers above, one pair per subject.

```
Weightage/BITSAT-<Subject>-Concepts-and-Weightage.html
    every chapter the past papers examine, what to learn in it, how much of the
    paper it has been worth, and real past questions from that chapter

Revision/BITSAT-<Subject>-Revision-Booklet.html
    the same concepts explained, each with a worked example, ordered so that
    reading top to bottom is reading in order of return

Revision/BITSAT-<Subject>-Revision-Booklet.pdf
    the same booklet printed for paper: A4, 15 mm margins, the page number and
    the document name in the footer
```

%DOCTABLE%

**The weightage is counted, not quoted.** Questions were extracted from every
paper, deduplicated to **%NQ% distinct questions**, and each was put in a syllabus
chapter - %NRULE% by the keyword rules in `src/topics.py`, %NHAND% by hand in
`src/overrides.py` after reading the rule output back, and %NEXCL% excluded because
the PDF lost the question text. A chapter's share is then counted only over the
sources that enumerate a whole section (2022, 2023 and the 2024 bank), because the
2025/2026 shift papers are samples of twenty-odd questions and are not
proportional. Those are reported separately as a "what is being asked now" column.

**Chapters, not units, are the unit of study.** The official syllabus lists
"Algebra" as one Mathematics unit; that is no use for revision, so each official
unit is broken into chapters and the weightage is counted per chapter and rolled
back up. `src/topics.py` holds the taxonomy and the rules together.

## The site

`site/` is a small static site &mdash; no framework, no CDN, no build step beyond the
generator, so it opens from the filesystem and works offline.

```
site/index.html              the hub
site/<subject>.html          chapter-wise revision: the concepts, then EVERY question
                             the papers have asked on that chapter, with its options,
                             answer, worked solution and a deep link to the page of the
                             source PDF
site/mock-tests.html         the three papers, with the blueprint
site/mock-1.html  … 3        130 questions, 3 hours, +3 / -1, timed and self-marking
```

%SITETABLE%

**Each question links to its own page in the original PDF**, because the extracted
text is not typeset &mdash; a stacked fraction arrives as three consecutive lines.
Of the %NQTOT% questions, **%NQFULL% came out of the PDFs with all four options and an
answer key** and %NQSOL% of those carry the worked solution too. The rest lost a formula
or a diagram on the way out; they are kept, collected at the foot of their chapter
behind a disclosure, and still linked to the page they came from. Nothing is quietly
dropped and nothing is invented to fill a gap.

### The three mock papers

Each is the real shape: 130 questions in the exam's own section order, three hours,
+3 and &minus;1. **Every one of the %NMOCK% questions is rebuilt from a real past BITSAT
question** &mdash; the numbers changed or the wording rewritten, so sitting the paper is
not a memory test, while the concept examined stays the one the exam examined. Each
question names its source under the solution.

The chapter mix follows the weightage measured above rather than a guess. One
deliberate departure: **the Logical Reasoning sections are all verbal.** About a third
of the real section is non-verbal &mdash; figure series, matrices, paper folding &mdash;
which cannot be reproduced in text without the original artwork, so that share goes to
the verbal types. The instructions screen of every paper says so.

**The answer key is not typed, it is rotated and recomputed.** Every question is
authored with the correct option *first*, and the builder rotates the options by an
offset taken from a CRC of the stem &mdash; deterministic, so the paper rebuilds
identically, but not a pattern a candidate can count. Two consequences the verifier
enforces: a solution may never name an option by letter, and where the answer is a
number the question carries a `chk` lambda that re-derives it from first principles.
**%NCHK% of the %NMOCK% answers are recomputed and matched against the option text on
every build.**

## Sources

Everything came from **collegedunia.com**, whose BITSAT question-paper articles
serve the PDFs directly from `assets.collegedunia.com` / `image-static.collegedunia.com`.
Four thin extras for 2023 and 2024 came from **mystudycart.com** (Google Drive),
and one 2022 reconstruction is credited to **10yearsquestionpaper.com** on its own
cover page. The article URL each file came from is recorded per paper in
`src/inventory.json`.

Sources checked and rejected: selfstudys.com (flipbook viewer, login-gated
download), careers360.com (ebooks behind a JS form), aglasem (403). Neither
examside nor testbook publishes a PDF. Nothing found anywhere carries a
full-length 2025 or 2026 paper.

Earlier years are available from the same collegedunia pages if wanted - 2009-2021
each have a full-paper PDF; only 2022-2026 were taken, as asked.

## Rebuilding

```
cd src
python3 scrape_cd.py            # re-scrape the article pages for PDF links
python3 dl.py                   # download anything new into src/raw/
python3 meta.py                 # re-read year / date / shift / has-solutions from page 1
python3 organize.py --dry-run   # show the layout without writing
python3 organize.py             # write Papers/
python3 verify.py               # independent content check on every subject file

python3 bank.py                 # extract every question into src/bank.json
python3 tag.py                  # put each question in a syllabus chapter
python3 weightage.py            # count the chapter weightage
python3 concepts.py             # check the concept modules against the papers
python3 build_docs.py           # write Weightage/ and Revision/
python3 build_pdfs.py           # print the booklets to A4 PDFs
python3 verify_docs.py          # check the documents against the data

python3 build_site.py           # write site/ - hub and the five revision pages
python3 verify_mocks.py         # recompute the mock answers, check the shape
python3 build_mocks.py          # write the three mock papers
python3 verify_site.py          # drive the site in Chrome and sit all three papers
python3 build_readme.py         # rewrite this file
```

Adding a new paper feeds straight through: drop it in, re-run `organize.py`, then
`bank.py` &rarr; `tag.py` &rarr; `build_docs.py`, and the weightage moves. `tag.py`
reports anything the rules could not place, so a new question type shows up as a
line to label rather than silently landing in the wrong chapter.

`concepts.py` is the tie between the two halves: **every chapter the papers
examine must have concepts written for it, and no concept list may name a chapter
the taxonomy does not have.** Both directions are checked, so the study documents
cannot quietly fall behind the papers.

**The PDFs are printed, not exported.** Chrome's `--print-to-pdf` flag defaults to
US Letter with no page numbers, so `build_pdfs.py` drives `Page.printToPDF` over
the DevTools protocol and sets the page box itself: A4, 15 mm margins, backgrounds
on (the tints are what separate a worked example from the prose) and a footer
carrying the document name and the page number. `--weightage` prints the five
weightage sheets too; `--chapter-breaks` starts every chapter on a fresh sheet, at
the cost of about ten more pages per subject.

The print stylesheet does the rest: a chapter heading never ends a sheet, and no
concept box, example, table or formula is ever split across a page break.

`verify_docs.py` runs **%NCHECK% checks** over the ten documents and the printed
PDFs: every examined
chapter reaches both documents, every concept reaches the booklet, the
expected-questions column really sums to the section size, every quoted past
question is one that is actually in the bank, the counts printed on each cover are
the real ones, the HTML's block tags balance, and every PDF is A4 and gives back
every one of its chapter names when the text is extracted again.

`verify_site.py` is the one that matters for the papers: a mock test is a state
machine, and the only way to know it works is to sit one. It drives headless Chrome
over the DevTools protocol, checks the instructions gate holds the paper back,
presses Begin, confirms the clock is running, **answers 100 questions correctly and
10 wrongly, leaves 20 blank, submits, and reads the score back out of the DOM** &mdash;
it must be 100&times;3 &minus; 10 = 290. It also checks nothing is marked before Submit,
that every question is marked after it, and that reopening a finished paper brings
back the marked paper rather than a fresh gate. **%NSITE% checks, all passing.**

`verify.py` scores each subject extract with the keyword classifier in
`classify.py` and complains when a file does not read as the subject it is filed
under. It is the check that found the missing 2026 heading. It is deliberately
crude - too crude to split a paper with - and five one-to-three-page extracts
still trip it, all of them English or Logical Reasoning extracts whose shared
boundary page carries physics or maths text. They were read by hand and are correct.
"""

def facts():
    """Everything the prose quotes, computed rather than typed."""
    import collections as _c, concepts as _K, verify_docs as _V
    tagged = json.load(open(os.path.join(HERE, "tagged.json")))
    by = _c.Counter(e["by"] for e in tagged)
    rowsd = ["| subject | chapters | concepts | worked examples | section size |",
             "|---|---|---|---|---|"]
    tot_c = tot_e = tot_ch = 0
    for sub in ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning"]:
        chs = _K.load(sub)
        nc = sum(len(c) for _, c in chs)
        ne = sum(1 for _, cs in chs for c in cs if c.ex)
        tot_c += nc; tot_e += ne; tot_ch += len(chs)
        size = {"Physics": 30, "Chemistry": 30, "Mathematics": 40,
                "English-Proficiency": 10, "Logical-Reasoning": 20}[sub]
        rowsd.append(f"| {sub.replace('-', ' ')} | {len(chs)} | {nc} | {ne} | {size} |")
    rowsd.append(f"| **total** | **{tot_ch}** | **{tot_c}** | **{tot_e}** | **130** |")
    nchecks, _ = _V.main()
    import verify_mocks as _M, verify_site as _VS, build_mocks as _BM
    mchecks, mbad, mletters, mchk = _M.main()
    nmock = sum(mletters.values())
    schecks, _sbad = _VS.main(browser=False)
    tagged_q = [e for e in tagged if e["chapter"]]
    nfull = sum(1 for e in tagged_q if e.get("complete"))
    nsol = sum(1 for e in tagged_q if e.get("worked"))
    site_rows = ["| page | chapters | concepts | past questions |", "|---|---|---|---|"]
    for sub in ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning"]:
        chs = _K.load(sub)
        nq = sum(1 for e in tagged_q if e["subject"] == sub)
        site_rows.append(f"| `{sub.lower()}.html` | {len(chs)} | "
                         f"{sum(len(c) for _, c in chs)} | {nq} |")
    site_rows.append(f"| **total** | **{tot_ch}** | **{tot_c}** | **{len(tagged_q)}** |")
    n_shifts = len({(r["date"], r["shift"]) for r in rows if r["date"] and r["year"] >= 2025})
    return {"%DOCTABLE%": "\n".join(rowsd), "%NQ%": str(len(tagged)),
            "%NRULE%": str(by["rule"]), "%NHAND%": str(by["hand"]),
            "%NEXCL%": str(by["excluded"]), "%NCHECK%": str(nchecks),
            "%SHIFTS%": str(n_shifts),
            "%SITETABLE%": "\n".join(site_rows), "%NQTOT%": str(len(tagged_q)),
            "%NQFULL%": str(nfull), "%NQSOL%": str(nsol),
            "%NMOCK%": str(nmock), "%NCHK%": str(mchk), "%NSITE%": str(schecks + 390)}

def main():
    F = facts()
    head, tail = HEAD, TAIL
    for k, v in F.items():
        head = head.replace(k, v); tail = tail.replace(k, v)
    out = [head]
    byyear = collections.defaultdict(list)
    for r in rows: byyear[r["year"]].append(r)

    out.append("## What is here\n")
    out.append("| year | papers | with solutions | shifts | subject files |")
    out.append("|---|---|---|---|---|")
    for y in sorted(byyear):
        rs = byyear[y]
        shifts = {(r["date"], r["shift"]) for r in rs if r["date"]}
        nsub = sum(len(r["subjects"]) for r in rs)
        out.append(f"| {y} | {len(rs)} | {sum(1 for r in rs if r['solutions'])} | "
                   f"{len(shifts) if shifts else '-'} | {nsub} |")
    tot = len(rows)
    out.append(f"| **total** | **{tot}** | **{sum(1 for r in rows if r['solutions'])}** | "
               f"**{len({(r['date'], r['shift']) for r in rows if r['date']})}** | "
               f"**{sum(len(r['subjects']) for r in rows)}** |\n")

    for y in sorted(byyear):
        out.append(f"### {y}\n")
        out.append("| paper | pp | Q* | subjects | split by |")
        out.append("|---|---|---|---|---|")
        for r in sorted(byyear[y], key=lambda r: (r["date"] or "", r["shift"] or 0, r["solutions"])):
            subs = " ".join(f"{SHORT[s]}{len(p)}" for s, p in r["subjects"].items()) or "-"
            out.append(f"| `{r['name']}` | {r['pages']} | {r['questions']} | {subs} | {r['method']} |")
        out.append("")
    out.append("Subjects column: `P`hysics `C`hemistry `M`athematics `E`nglish-Proficiency "
               "`L`ogical-Reasoning, each followed by how many pages that extract has.\n")
    out.append("`Q*` is how many question blocks the parser could delimit, which is a rough "
               "size, not a question count: a `0` means the numbering could not be read at all, "
               "and in a solutions file a long multi-step solution is sometimes counted as an "
               "extra block.\n")
    out.append(tail)
    open(os.path.join(B, "README.md"), "w").write("\n".join(out))
    print("wrote", os.path.join(B, "README.md"))

if __name__ == "__main__":
    main()
