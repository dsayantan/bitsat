import re, subprocess, os

QPATS = [
    ("Question N", re.compile(r'(?m)^[ \t]*Question[ \t]+(\d{1,3})\b[.:)]?')),
    ("Ques N",     re.compile(r'(?m)^[ \t]*Ques[ \t.]*(\d{1,3})[.:)]')),
    ("N.",         re.compile(r'(?m)^[ \t]*(\d{1,3})[.)][ \t]+(?=\S)')),
]
SECPAT = re.compile(r'(?im)^[ \t]*(?:part\s*[-–\s]*[IVX\d]*\s*[:\-–]?\s*)?(PHYSICS|CHEMISTRY|MATHEMATICS|MATHS|ENGLISH\s+PROFICIENCY|ENGLISH|LOGICAL\s+REASONING|BIOLOGY)\s*(?:MEMORY[\s-]*BASED\s+QUESTIONS?)?\s*[:\-–(]?\s*$')
NORM = {"MATHS":"Mathematics","MATHEMATICS":"Mathematics","PHYSICS":"Physics","CHEMISTRY":"Chemistry",
        "ENGLISH":"English-Proficiency","ENGLISH PROFICIENCY":"English-Proficiency",
        "LOGICAL REASONING":"Logical-Reasoning","BIOLOGY":"Biology"}

def flatten(path):
    txt = subprocess.run(["pdftotext",path,"-"],capture_output=True,text=True).stdout
    pages = txt.split("\f")
    while pages and not pages[-1].strip(): pages.pop()   # pdftotext ends with a form feed
    flat=""; offsets=[]
    for i,pg in enumerate(pages,1):
        offsets.append((len(flat), i)); flat += pg + "\n"
    def page_at(pos):
        p=1
        for off,pg in offsets:
            if off<=pos: p=pg
            else: break
        return p
    return flat, len(pages), page_at


INSTR = re.compile(r"(?i)duration of exam|total number of questions|section-?wise distribution|"
                   r"type of questions|marking scheme|negative marking|each question has four options|"
                   r"questions are designed to test|mode: *computer|^sections:|total marks|"
                   r"read the following instructions|subjects:|part i+v?:")

def _best_run(hits):
    """hits: list of (n, pos) in document order. Return the longest chain whose
    numbers increase by 1..3, preferring chains that start at 1 or 2."""
    return hits  # unused

def questions(path):
    flat, npages, page_at = flatten(path)
    best=[]; bestname=None; bestscore=-1
    for name, pat in QPATS:
        hits=[(int(m.group(1)), m.start()) for m in pat.finditer(flat)]
        for i in range(len(hits)):
            if hits[i][0] > 2: continue
            chain=[hits[i]]; last=hits[i][0]
            for j in range(i+1,len(hits)):
                n,pos=hits[j]
                if last < n <= last+3:
                    chain.append((n,pos)); last=n
            # score: questions that are not boilerplate instruction items
            score=0
            for k,(n,pos) in enumerate(chain):
                end = chain[k+1][1] if k+1<len(chain) else min(len(flat), pos+900)
                seg = flat[pos:end]
                if not INSTR.search(seg[:200]): score+=1
            if score>bestscore or (score==bestscore and len(chain)>len(best)):
                best, bestname, bestscore = chain, name, score
    out=[]
    for i,(n,pos) in enumerate(best):
        end = best[i+1][1] if i+1<len(best) else len(flat)
        out.append(dict(n=n, page=page_at(pos), pos=pos, end=end,
                        endpage=page_at(max(pos,end-2)), text=flat[pos:end]))
    secs=[]
    for m in SECPAT.finditer(flat):
        secs.append(dict(sub=NORM[re.sub(r"\s+"," ",m.group(1).upper())], pos=m.start(), page=page_at(m.start())))
    return dict(flat=flat, npages=npages, qs=out, pat=bestname, secs=secs)
