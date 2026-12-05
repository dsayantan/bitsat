# -*- coding: utf-8 -*-
"""Print the revision booklets to A4 PDFs, for paper.

    python3 build_pdfs.py                  # the five revision booklets
    python3 build_pdfs.py --weightage      # the five weightage sheets as well
    python3 build_pdfs.py --chapter-breaks # start every chapter on a fresh sheet

Chrome's `--print-to-pdf` flag defaults to US Letter and no page numbers, so this
drives Page.printToPDF over the DevTools protocol instead and sets the page box
itself: A4, 15 mm margins, backgrounds on (the tints are what separate a worked
example from the prose), and a footer carrying the document name and the page
number - which is what you want the moment the stack leaves the printer.

Two traps this encodes, both learned the hard way elsewhere in this repository:
launch Chrome *on the page* and pick the target by title, because attaching to
whatever target comes back first lands on a non-page target whose every evaluate
returns null; and websocket-client sends an Origin header that Chrome rejects on
the DevTools endpoint, so pass --remote-allow-origins=* and suppress_origin.
"""
import os, sys, json, time, base64, socket, subprocess, shutil, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.dirname(HERE)
SUBJECTS = ["Physics", "Chemistry", "Mathematics", "English-Proficiency", "Logical-Reasoning"]

A4_W, A4_H = 8.27, 11.69          # inches
MARGIN     = 0.59                 # 15 mm

FOOTER = """<div style="width:100%;font-family:system-ui,-apple-system,sans-serif;
 font-size:7.5pt;color:#6b7280;padding:0 15mm;display:flex;justify-content:space-between">
 <span>%TITLE%</span><span class="pageNumber"></span></div>"""
HEADER = '<div style="height:0"></div>'


def _free_port():
    s = socket.socket(); s.bind(("", 0)); p = s.getsockname()[1]; s.close(); return p


class Chrome:
    def __init__(self, first_url):
        import websocket
        self.port = _free_port()
        self.profile = tempfile.mkdtemp(prefix="bitsat-pdf-")
        self.proc = subprocess.Popen(
            ["google-chrome", "--headless=new", f"--remote-debugging-port={self.port}",
             f"--user-data-dir={self.profile}", "--no-first-run", "--no-default-browser-check",
             "--disable-gpu", "--remote-allow-origins=*", "--hide-scrollbars", first_url],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.ws = None; self.msg = 0
        for _ in range(120):
            try:
                tabs = json.loads(self._http("/json/list"))
                pages = [t for t in tabs if t.get("type") == "page" and t.get("webSocketDebuggerUrl")]
                if pages:
                    self.ws = websocket.create_connection(
                        pages[0]["webSocketDebuggerUrl"], suppress_origin=True, timeout=180)
                    return
            except Exception:
                pass
            time.sleep(0.25)
        raise RuntimeError("Chrome did not come up on the debugging port")

    def _http(self, path):
        import urllib.request
        return urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=5).read().decode()

    def call(self, method, **params):
        self.msg += 1
        self.ws.send(json.dumps({"id": self.msg, "method": method, "params": params}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get("id") == self.msg:
                if "error" in m: raise RuntimeError(f"{method}: {m['error']}")
                return m.get("result", {})

    def render(self, url, title, chapter_breaks=False):
        self.call("Page.enable")
        self.call("Page.navigate", url=url)
        # wait for the document to finish rather than guessing at a sleep
        for _ in range(200):
            r = self.call("Runtime.evaluate", expression="document.readyState", returnByValue=True)
            if r.get("result", {}).get("value") == "complete": break
            time.sleep(0.1)
        if chapter_breaks:
            self.call("Runtime.evaluate",
                      expression="document.body.classList.add('chbreaks')", returnByValue=True)
        # print the *print* stylesheet, not the screen one
        self.call("Emulation.setEmulatedMedia", media="print")
        res = self.call("Page.printToPDF",
                        paperWidth=A4_W, paperHeight=A4_H,
                        marginTop=MARGIN, marginBottom=MARGIN,
                        marginLeft=MARGIN, marginRight=MARGIN,
                        printBackground=True, preferCSSPageSize=False,
                        displayHeaderFooter=True,
                        headerTemplate=HEADER,
                        footerTemplate=FOOTER.replace("%TITLE%", title))
        return base64.b64decode(res["data"])

    def close(self):
        try:
            if self.ws: self.ws.close()
        except Exception: pass
        self.proc.terminate()
        try: self.proc.wait(timeout=10)
        except Exception: self.proc.kill()
        shutil.rmtree(self.profile, ignore_errors=True)


def jobs(weightage=False):
    out = []
    for s in SUBJECTS:
        out.append(("Revision", f"BITSAT-{s}-Revision-Booklet",
                    f"BITSAT {s.replace('-', ' ')} — Revision Booklet"))
    if weightage:
        for s in SUBJECTS:
            out.append(("Weightage", f"BITSAT-{s}-Concepts-and-Weightage",
                        f"BITSAT {s.replace('-', ' ')} — Concepts and Weightage"))
    return out


def main(weightage=False, chapter_breaks=False):
    todo = jobs(weightage)
    first = "file://" + os.path.join(OUT, todo[0][0], todo[0][1] + ".html")
    ch = Chrome(first)
    written = []
    try:
        for folder, name, title in todo:
            src = os.path.join(OUT, folder, name + ".html")
            if not os.path.exists(src):
                print(f"  !! missing {src}"); continue
            pdf = ch.render("file://" + src, title, chapter_breaks)
            dst = os.path.join(OUT, folder, name + ".pdf")
            open(dst, "wb").write(pdf)
            written.append(dst)
    finally:
        ch.close()
    return written


def pages(path):
    import re
    r = subprocess.run(["pdfinfo", path], capture_output=True, text=True)
    m = re.search(r"Pages:\s*(\d+)", r.stdout)
    sz = re.search(r"Page size:\s*(.+)", r.stdout)
    return (int(m.group(1)) if m else -1, sz.group(1).strip() if sz else "?")


if __name__ == "__main__":
    w = "--weightage" in sys.argv
    cb = "--chapter-breaks" in sys.argv
    written = main(w, cb)
    total = 0
    for p in written:
        n, sz = pages(p)
        total += n
        print(f"  {os.path.relpath(p, OUT):<58} {n:>3} pp   {sz}")
    print(f"{len(written)} PDFs, {total} pages"
          + ("  (chapter breaks on)" if cb else ""))
