# -*- coding: utf-8 -*-
"""Constructors for the concept data modules.

One concept is one thing worth knowing, and it carries everything both documents
need: the weightage sheet prints `name` and `idea`; the revision booklet prints
all of it.

    C(name, idea, formula=..., detail=..., ex=(question, working, answer), trap=...)

`formula` and the example's working are HTML, so the helpers in doc_lib are used
directly - f() for a stacked fraction, sup/sub, rt() for a root.
"""
import collections

Concept = collections.namedtuple(
    "Concept", "name idea formula detail ex trap")

def C(name, idea, formula=None, detail=None, ex=None, trap=None):
    assert name and idea, name
    if ex is not None:
        assert len(ex) == 3, f"{name}: example is (question, working, answer)"
    return Concept(name, idea, formula, detail, ex, trap)

def CH(chapter, concepts):
    assert concepts, chapter
    return (chapter, concepts)

def check(module_chapters, subject, tagged_chapters):
    """Every chapter the papers actually use must have concepts, and no concept
    list may name a chapter that is not in the taxonomy."""
    have = {c for c, _ in module_chapters}
    bad = []
    for c in sorted(tagged_chapters - have):
        bad.append(f"{subject}: chapter '{c}' is examined but has no concepts")
    for c in sorted(have - tagged_chapters):
        bad.append(f"{subject}: concepts written for '{c}', which is not a chapter")
    dup = [c for c in have if [x for x, _ in module_chapters].count(c) > 1]
    for c in dup: bad.append(f"{subject}: chapter '{c}' listed twice")
    return bad
