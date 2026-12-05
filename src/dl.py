import json, os, re, subprocess, hashlib, sys
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
data = json.load(open("cd_articles.json"))
os.makedirs("raw", exist_ok=True)
urls = []
for art, pdfs in data.items():
    for p in pdfs:
        urls.append((art, p))
print(len(urls), "pdf urls")
seen = {}
for art, u in urls:
    name = u.rsplit("/",1)[-1]
    fp = os.path.join("raw", name)
    if not os.path.exists(fp) or os.path.getsize(fp) < 2000:
        r = subprocess.run(["curl","-sL","--max-time","180","-A",UA,"-o",fp,"-w","%{http_code} %{size_download} %{content_type}",u],capture_output=True,text=True)
        print(name[:70], r.stdout)
    h = hashlib.sha256(open(fp,'rb').read()).hexdigest()[:16]
    seen.setdefault(h, []).append((art, name))
json.dump({k:v for k,v in seen.items()}, open("hashes.json","w"), indent=1)
print("distinct files:", len(seen), "of", len(urls))
