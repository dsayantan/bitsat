# -*- coding: utf-8 -*-
"""Constructors for the mock-test banks.

    Q(chapter, stem, "correct | wrong | wrong | wrong", solution, src="2023 Q31")

The options are split on a pipe **with whitespace on both sides**, so an option
may itself contain a bare pipe - "ln|sec x| + C" is one option, not three.

**The correct option is always written first.** That is the only way to author
390 questions and still check them, and the builder rotates each question's
options by an offset derived from its own stem, so the printed key is spread and
the rotation is deterministic - the same paper is produced every build.

Two consequences:
  * a solution must never name an option by its letter, because the letter is
    decided at build time.  `verify_mocks.py` fails the build if one does.
  * the first option must actually be the right answer.  Where the answer is a
    number that can be recomputed, pass `chk=lambda: <value>` and the verifier
    re-derives it from first principles and matches it against the option text.
"""
import collections, re, zlib

Question = collections.namedtuple("Question", "ch stem opts sol src chk")

def Q(ch, stem, opts, sol, src=None, chk=None):
    o = [x.strip() for x in re.split(r"\s\|\s", opts)]
    assert len(o) == 4, f"{stem[:50]!r}: {len(o)} options, need 4"
    assert len(set(o)) == 4, f"{stem[:50]!r}: two options are identical"
    assert all(o), f"{stem[:50]!r}: an option is empty"
    assert stem.strip(), "empty stem"
    assert sol and len(sol) > 15, f"{stem[:50]!r}: solution too thin"
    return Question(ch, stem.strip(), o, sol.strip(), src, chk)


def rotate(q, i):
    """-> (options in printed order, the letter the answer landed on).

    The offset comes from the stem, not from the question number, so a student
    cannot learn the pattern by counting.  crc32 rather than a character sum,
    which clumps, and rather than hash(), which is salted per process and would
    make the paper different on every build."""
    off = zlib.crc32(q.stem.encode("utf-8")) % 4
    opts = q.opts[-off:] + q.opts[:-off] if off else list(q.opts)
    return opts, "ABCD"[opts.index(q.opts[0])]


# the real paper: 130 questions in these proportions
SHAPE = [("Physics", 30), ("Chemistry", 30), ("English-Proficiency", 10),
         ("Logical-Reasoning", 20), ("Mathematics", 40)]
MARKS_RIGHT, MARKS_WRONG, MINUTES = 3, -1, 180
