#!/usr/bin/env python3
"""Extract PDF page images for all BITSAT questions.

For each question in tagged.json, renders the source PDF page as a JPEG
and saves it to site/images/<paper>-p<page>.jpg.

Usage: python3 src/extract_images.py
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PAPERS_DIR = os.path.join(ROOT, "Papers")
IMAGES_DIR = os.path.join(ROOT, "site", "images")
TAGGED = os.path.join(HERE, "tagged.json")

os.makedirs(IMAGES_DIR, exist_ok=True)

try:
    import fitz  # PyMuPDF
except ImportError:
    sys.exit("PyMuPDF not installed: pip install pymupdf")

with open(TAGGED) as f:
    questions = json.load(f)

# Deduplicate: collect unique (paper, page, year) triples
to_render = {}
for q in questions:
    paper = q.get("src_paper")
    page  = q.get("src_page")
    year  = q.get("src_year") or (q.get("years") or [None])[0]
    if not (paper and page and year):
        continue
    key = f"{paper}-p{page}"
    if key not in to_render:
        to_render[key] = (paper, int(page), int(year))

print(f"Unique (paper, page) pairs to render: {len(to_render)}")

written = 0
skipped = 0
missing = 0
errors  = 0

for i, (key, (paper, page_no, year)) in enumerate(sorted(to_render.items()), 1):
    out_path = os.path.join(IMAGES_DIR, key + ".jpg")
    if os.path.exists(out_path):
        skipped += 1
        continue

    pdf_path = os.path.join(PAPERS_DIR, str(year), paper + ".pdf")
    if not os.path.exists(pdf_path):
        missing += 1
        continue

    try:
        doc = fitz.open(pdf_path)
        idx = page_no - 1  # fitz is 0-indexed
        if idx < 0 or idx >= len(doc):
            errors += 1
            doc.close()
            continue
        pg = doc[idx]
        # 120 DPI: scale factor = 120/72
        mat = fitz.Matrix(120 / 72, 120 / 72)
        pix = pg.get_pixmap(matrix=mat, colorspace=fitz.csRGB)
        pix.save(out_path, jpg_quality=70)
        doc.close()
        written += 1
        if written % 50 == 0:
            print(f"  [{i}/{len(to_render)}] written {written}...")
    except Exception as e:
        errors += 1
        print(f"  ERROR {key}: {e}")

print(f"\nDone: {written} written, {skipped} already existed, "
      f"{missing} PDF missing, {errors} errors.")
