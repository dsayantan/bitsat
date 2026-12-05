import os,re,subprocess,hashlib,json

MON={'january':1,'february':2,'march':3,'april':4,'may':5,'june':6,'july':7,'august':8,'september':9,'october':10,'november':11,'december':12}
MONN={v:k.capitalize() for k,v in MON.items()}

def pagetext(p):
    return subprocess.run(["pdftotext",p,"-"],capture_output=True,text=True).stdout

def meta(fn, txt, path=None):
    head=" ".join([l.strip() for l in txt.split("\f")[0].splitlines() if l.strip()][:3])
    if len(head) < 15 and path:   # image-only first page: fall back to the PDF Title
        info=subprocess.run(["pdfinfo",path],capture_output=True,text=True).stdout
        t=re.search(r"Title:\s*(.+)", info)
        if t: head = t.group(1).strip()
    src = head
    year=None
    m=re.search(r'BITSAT\s*[-–]?\s*(?:Paper\s*)?(20\d\d)', head, re.I)
    if m: year=int(m.group(1))
    if not year:
        m=re.search(r'(20\d\d)', fn); year=int(m.group(1)) if m else None
    day=mon=None
    m=re.search(r'(january|february|march|april|may|june|july|august|september|october|november|december)\s*[-\s]*(\d{1,2})(?:st|nd|rd|th)?', head, re.I)
    if m: mon=MON[m.group(1).lower()]; day=int(m.group(2))
    else:
        m=re.search(r'(\d{1,2})(?:st|nd|rd|th)?\s+(january|february|march|april|may|june|july|august|september|october|november|december)', head, re.I)
        if m: day=int(m.group(1)); mon=MON[m.group(2).lower()]
    shift=None
    m=re.search(r'shift\s*[-–\s]*(\d)', head, re.I)
    if m: shift=int(m.group(1))
    withsol = bool(re.search(r'with\s+(answers?|solutions?|answer\s+key)', head, re.I)) or bool(re.search(r'\bsolved\s+paper\b', head, re.I))
    if re.search(r'Solved Paper', head, re.I): withsol=True
    return dict(head=head[:150], year=year, month=mon, day=day, shift=shift, withsol=withsol)

rows=[]
for f in sorted(os.listdir("raw")):
    p="raw/"+f
    txt=pagetext(p)
    npages=int(re.search(r'Pages:\s*(\d+)',subprocess.run(["pdfinfo",p],capture_output=True,text=True).stdout).group(1))
    m=meta(f,txt,p)
    m['file']=f; m['pages']=npages
    m['th']=hashlib.sha256(re.sub(r'\s+','',txt).encode()).hexdigest()[:12]
    rows.append(m)
json.dump(rows,open("meta.json","w"),indent=1)
# dedupe report
from collections import defaultdict
d=defaultdict(list)
for r in rows: d[r['th']].append(r['file'])
print("DUPLICATE GROUPS:")
for k,v in d.items():
    if len(v)>1: print("  ",v)
print()
for r in sorted(rows,key=lambda r:(r['year'] or 0, r['month'] or 0, r['day'] or 0, r['shift'] or 0, r['withsol'])):
    tag=f"{r['year']}"
    if r['month']: tag+=f"-{MONN[r['month']]}-{r['day']:02d}"
    if r['shift']: tag+=f"-Shift-{r['shift']}"
    tag+= "-Solutions" if r['withsol'] else "-QP"
    print(f"{tag:<34} p{r['pages']:<4} {r['th']} {r['file'][:46]}")
    print(f"        {r['head'][:120]}")
