# -*- coding: utf-8 -*-
"""Logical Reasoning concepts. 20 questions of the 130 - the same weight as
Physics or Chemistry, and the section most candidates neglect."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concept_kit import C, CH
from doc_lib import dm

CHAPTERS = [

CH("Figure Series, Matrices & Pattern Perception", [
 C("Track one change at a time",
   "Rotation, reflection, shading, count of elements, position - isolate each and check it across the series separately.",
   detail="Most non-verbal series combine exactly two rules, for instance a 90&deg; rotation with "
          "one extra dot per step. Finding one rule usually eliminates two options."),
 C("Rotation against reflection",
   "A rotated figure keeps its handedness; a reflected one reverses it.",
   trap="If an inner element's left/right relationship has flipped, the transformation is a "
        "reflection, not a rotation - however similar the outlines look."),
 C("Figure matrices",
   "Read a 3&times;3 matrix along the rows <i>and</i> the columns; the rule that works both ways is the right one.",
   detail="Often the third cell is the first combined with the second - elements common to both "
          "cancel, or elements in exactly one survive."),
 C("Embedded and hidden figures",
   "The target must appear at the same scale and orientation unless the question allows rotation.",
   detail="Trace one distinctive feature of X - a notch, or its single acute angle - and look only "
          "for that. Checking one feature rules out two or three options in seconds, where comparing "
          "whole outlines does not."),
 C("Counting triangles and squares",
   "Count by size class: smallest first, then pairs, then the whole.",
   ex=("How many triangles are there in a triangle with all three medians drawn?",
       "6 smallest, 6 made of two adjacent smallest, 3 halves cut off by a single median, and the "
       "whole triangle: 6 + 6 + 3 + 1.",
       "16")),
 C("Paper folding and cutting",
   "Unfold in reverse order, mirroring the cuts about each fold line in turn.",
   detail="A single fold gives a figure symmetric about the fold line; two folds give four-fold symmetry."),
 C("Mirror and water images",
   "A mirror image reverses left and right; a water image reverses top and bottom.",
   detail="Letters symmetric about a vertical axis (A, H, I, M, O, T, U, V, W, X, Y) are their own "
          "mirror image; those symmetric about a horizontal axis (B, C, D, E, H, I, K, O, X) are "
          "their own water image."),
]),

CH("Series Completion & Alphabet Tests", [
 C("Number series - take differences",
   "First differences, then second differences; if neither settles, look for &times;, squares or primes.",
   ex=("3, 6, 11, 18, 27, ?",
       "Differences 3, 5, 7, 9 - the next is 11.",
       "38")),
 C("Common series patterns",
   "n<sup>2</sup> &plusmn; k, n<sup>2</sup> + n, alternating two interleaved series, or each term from the two before it.",
   ex=("2, 6, 12, 20, ?",
       "n(n+1): 1&times;2, 2&times;3, 3&times;4, 4&times;5, so 5&times;6.",
       "30")),
 C("Letter series - convert to numbers",
   "Write A = 1 &hellip; Z = 26 and the pattern becomes arithmetic.",
   ex=("X24C, V22E, T20G, ?",
       "First letter back 2 (X, V, T, R), number down 2 (24, 22, 20, 18), last letter forward 2 (C, E, G, I).",
       "R18I")),
 C("Letter clusters",
   "Handle each position of the cluster as its own series.",
   ex=("TULG, WRPC, ? - find the next.",
       "Position 1: T&rarr;W is +3. Position 2: U&rarr;R is &minus;3. Position 3: L&rarr;P is +4. Position 4: G&rarr;C is &minus;4. "
       "Apply the same four shifts again: W+3 = Z, R&minus;3 = O, P+4 = T, C&minus;4 = Y.",
       "ZOTY"),
   trap="Do not look for one rule across the whole cluster. Each letter position has its own."),
 C("Dictionary order",
   "Compare letter by letter from the left; the first difference decides.",
   ex=("Order: 1. Flunching 2. Fluntlock 3. Flunpites 4. Flunkers",
       "All share <i>Flun</i>; then compare c, t, p, k &rarr; c &lt; k &lt; p &lt; t.",
       "1, 4, 3, 2")),
 C("Words that cannot be formed",
   "Every letter of the candidate must be available in the source word, counting repeats.",
   detail="Check the rare letters first - if the source has one N and the candidate needs two, it fails immediately."),
]),

CH("Analogy, Classification & Chart Logic", [
 C("Name the relationship in words",
   "Say it out loud - 'a needle is the tool used to sew' - then test each option against that sentence.",
   ex=("Needle : Sew :: Microscope : ?",
       "A needle is the instrument used for sewing, so a microscope is the instrument used for &hellip;",
       "Magnifying / observing")),
 C("Common analogy types",
   "Tool&ndash;function, worker&ndash;workplace, part&ndash;whole, cause&ndash;effect, synonym, antonym, degree.",
   trap="If two options both fit loosely, tighten the sentence until only one survives - the "
        "relationship is always the most specific one that works."),
 C("Number analogies",
   "Look for the operation between the pair: difference, ratio, square, cube, or a digit rule.",
   ex=("7 : 56 :: 9 : ?",
       "7 &times; 8 = 56, i.e. n(n+1).",
       "90")),
 C("Odd one out",
   "Find what three share; the fourth breaks it.",
   detail="With word pairs, the relationship inside each pair is what must match, not the words themselves."),
 C("Data and chart questions",
   "Read the axis labels and units before the numbers, and do the arithmetic on the changes, not the totals.",
   ex=("The mean of 50 students is 64. Two marks were recorded as 38 and 42 instead of 83 and 24. Find the correct mean.",
       "Net correction = (83 + 24) &minus; (38 + 42) = +27, spread over 50 students.",
       "64 + 27/50 = 64.54")),
]),

CH("Logical Deduction & Syllogism", [
 C("Syllogism - only what must follow",
   "A conclusion is valid only if it holds in <b>every</b> arrangement consistent with the premises.",
   ex=("All roses are flowers. Some flowers are red. Which must be true?",
       "The red flowers need not be the roses. Nothing about roses and red follows.",
       "None of the conclusions follows")),
 C("Draw the Venn diagram",
   "<i>All A are B</i> puts A inside B; <i>Some A are B</i> overlaps them; <i>No A is B</i> separates them.",
   detail="If you can draw one diagram consistent with the premises in which the conclusion is false, "
          "the conclusion does not follow."),
 C("Some / All traps",
   "<i>All A are B</i> does not give <i>All B are A</i>. <i>Some A are B</i> does give <i>Some B are A</i>.",
   trap="<i>Some A are not B</i> and <i>Some A are B</i> can both be true at once; neither implies the other."),
 C("Statistical statements are not universal",
   "'60% of X did Y' says nothing certain about a particular member of X.",
   ex=("60% of government employees went on strike. Mr Gopal is a government employee. What follows?",
       "He may or may not have struck; 60% is not all.",
       "Nothing definite about Mr Gopal")),
 C("Venn diagrams for class relationships",
   "Ask, for each pair, whether one class is inside the other, overlaps it, or is separate.",
   ex=("Represent: Profit, Dividend, Income.",
       "Dividend is a kind of profit, and both are kinds of income.",
       "Two nested circles inside a larger one")),
]),

CH("Coding-Decoding & Blood Relations", [
 C("Letter-shift codes",
   "Find the shift on the first letter and test it on the rest.",
   ex=("CAT is written DBU. How is DOG written?",
       "Each letter moves forward one place.",
       "EPH")),
 C("Value codes",
   "A = 1 &hellip; Z = 26, then apply whatever arithmetic the question names.",
   ex=("BITS is coded as the sum of its letter values. Find the code.",
       "B=2, I=9, T=20, S=19.",
       "50")),
 C("Symbol substitution",
   "Rewrite the sentence with the symbols and then just do the arithmetic, respecting BODMAS.",
   ex=("If 'when' = &times;, 'you' = &divide;, 'come' = &minus;, 'will' = +, find 12 when 4 you 2 will 3 come 1.",
       "12 &times; 4 &divide; 2 + 3 &minus; 1 = 24 + 3 &minus; 1.",
       "26")),
 C("Blood relations - draw the tree",
   "Males on one side, females on the other, generations as rows; never hold it in your head.",
   ex=("Daya has a brother Anil. Daya is the son of Chandra. Bimal is Chandra's father. How is Anil related to Bimal?",
       "Anil and Daya are Chandra's sons, and Chandra is Bimal's child.",
       "Grandson")),
 C("Pointing-to-a-photograph puzzles",
   "Work from the end of the sentence backwards - the last clause names the person in the photograph.",
   ex=("'I have no brothers or sisters, but that man's father is my father's son.' Who is in the photograph?",
       "<i>My father's son</i> can only be the speaker, so the man's father is the speaker.",
       "The speaker's son"),
   trap="Read <i>my father's son</i> literally. With no siblings it must be the speaker himself."),
]),

CH("Arrangements & Puzzles", [
 C("Build a grid",
   "Write the positions across the top and the attributes down the side, then fill in what is certain.",
   detail="Start with the most restrictive clue - one that fixes a position outright - not with the first clue given."),
 C("Circular arrangements",
   "Fix one person and place the rest relative to them; note whether they face the centre.",
   trap="Facing the centre reverses left and right. Someone's 'immediate left' is your right as you "
        "look at the diagram."),
 C("Ranking and comparison",
   "Turn every clue into an inequality on one line, then merge them into a single chain.",
   ex=("Five cars A&ndash;E are differently priced. B is costlier than C but cheaper than A; D is cheaper "
       "than C; E is the costliest. Which is the third costliest?",
       "C &lt; B &lt; A and D &lt; C and E on top: E &gt; A &gt; B &gt; C &gt; D.",
       "B")),
 C("Direction sense",
   "Draw it. Take north as up and turn the page rather than rotating it in your head.",
   detail="Net displacement is the vector sum; the shortest distance back is the hypotenuse of the "
          "net east-west and north-south legs."),
]),
]
