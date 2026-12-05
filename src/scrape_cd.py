import re, subprocess, json, os, sys, time

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"

def get(url):
    r = subprocess.run(["curl","-sL","--max-time","60","-A",UA,url],capture_output=True)
    return r.stdout.decode("utf-8","replace")

# collect article urls from year pages
arts = set()
for y in (2022,2023,2024,2025,2026):
    h = open(f"pages/cd_{y}.html",encoding="utf-8",errors="replace").read()
    for m in re.findall(r'https://collegedunia\.com/(?:news|articles)/[A-Za-z0-9\-]*bitsat[A-Za-z0-9\-]*', h):
        if re.search(r'bitsat-20(2[2-9])', m):
            arts.add(m.rstrip('\\'))

arts = sorted(arts)
print(f"{len(arts)} article pages", file=sys.stderr)
os.makedirs("arts", exist_ok=True)
found = {}
for u in arts:
    slug = u.rsplit("/",1)[-1]
    fp = f"arts/{slug}.html"
    if not os.path.exists(fp) or os.path.getsize(fp) < 5000:
        html = get(u)
        open(fp,"w",encoding="utf-8").write(html)
        time.sleep(0.5)
    else:
        html = open(fp,encoding="utf-8",errors="replace").read()
    pdfs = sorted(set(re.findall(r'https://(?:image-static|assets|images)\.collegedunia\.com/public/image/[^"\'\s<>\\]*\.pdf', html)))
    pdfs = [p for p in pdfs if 'BITSAT' in p or 'bitsat' in p]
    found[u] = pdfs
    print(f"{slug}: {len(pdfs)}", file=sys.stderr)
    for p in pdfs: print("   ", p, file=sys.stderr)

json.dump(found, open("cd_articles.json","w"), indent=1)
