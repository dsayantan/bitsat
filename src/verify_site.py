# -*- coding: utf-8 -*-
"""Drive the site in a real browser and check it behaves.

The revision pages are checked statically (every chapter, concept and question
reaches the page), but a mock paper is a state machine and the only way to know
it works is to sit one: begin it, answer some questions, submit, and read the
marking back out of the DOM.

Two traps this encodes, both learned elsewhere in this repository: launch Chrome
*on the page* and pick the target by title, because attaching to whatever target
comes back first lands on a non-page target whose every evaluate returns null;
and websocket-client sends an Origin header Chrome rejects on the DevTools
endpoint, so pass --remote-allow-origins=* and suppress_origin.
"""
import os, re, sys, json, time, socket, subprocess, tempfile, shutil, html, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_lib as S
import concepts as K
import verify_mocks as V
from mock_kit import SHAPE, rotate, MARKS_RIGHT, MARKS_WRONG

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(os.path.dirname(HERE), "site")
PAGES = {"Physics": "physics.html", "Chemistry": "chemistry.html",
         "Mathematics": "mathematics.html", "English-Proficiency": "english-proficiency.html",
         "Logical-Reasoning": "logical-reasoning.html"}


def strip(h):
    h = re.sub(r"<style.*?</style>", " ", h, flags=re.S)
    h = re.sub(r"<script.*?</script>", " ", h, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h)))


class Chrome:
    def __init__(self, url):
        import websocket
        s = socket.socket(); s.bind(("", 0)); self.port = s.getsockname()[1]; s.close()
        self.profile = tempfile.mkdtemp(prefix="bitsat-site-")
        self.proc = subprocess.Popen(
            ["google-chrome", "--headless=new", f"--remote-debugging-port={self.port}",
             f"--user-data-dir={self.profile}", "--no-first-run", "--disable-gpu",
             "--remote-allow-origins=*", "--hide-scrollbars", url],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.ws = None; self.n = 0
        import urllib.request
        for _ in range(120):
            try:
                tabs = json.loads(urllib.request.urlopen(
                    f"http://127.0.0.1:{self.port}/json/list", timeout=5).read().decode())
                pg = [t for t in tabs if t.get("type") == "page" and t.get("webSocketDebuggerUrl")]
                if pg:
                    self.ws = websocket.create_connection(
                        pg[0]["webSocketDebuggerUrl"], suppress_origin=True, timeout=90)
                    return
            except Exception: pass
            time.sleep(0.25)
        raise RuntimeError("Chrome did not start")

    def call(self, method, **p):
        self.n += 1
        self.ws.send(json.dumps({"id": self.n, "method": method, "params": p}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get("id") == self.n:
                if "error" in m: raise RuntimeError(f"{method}: {m['error']}")
                return m.get("result", {})

    def goto(self, url):
        self.call("Page.enable"); self.call("Page.navigate", url=url)
        for _ in range(200):
            if self.js("document.readyState") == "complete": break
            time.sleep(0.1)
        time.sleep(0.3)

    def js(self, expr):
        r = self.call("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        return r.get("result", {}).get("value")

    def close(self):
        try: self.ws.close()
        except Exception: pass
        self.proc.terminate()
        try: self.proc.wait(timeout=10)
        except Exception: self.proc.kill()
        shutil.rmtree(self.profile, ignore_errors=True)


def static_checks():
    checks = 0; bad = []
    bank = json.load(open(os.path.join(HERE, "tagged.json")))
    for subject, page in PAGES.items():
        p = os.path.join(SITE, page)
        checks += 1
        if not os.path.exists(p): bad.append(f"missing {page}"); continue
        txt = strip(open(p).read())
        for ch, cs in K.load(subject):
            checks += 1
            if ch not in txt: bad.append(f"{page}: chapter '{ch}' missing")
            for c in cs:
                checks += 1
                if strip(c.name).strip() not in txt:
                    bad.append(f"{page}: concept '{c.name}' missing")
        # every tagged question for this subject must appear
        n_on_page = open(p).read().count('class="qc')
        n_bank = sum(1 for e in bank if e["subject"] == subject and e["chapter"])
        checks += 1
        if n_on_page != n_bank:
            bad.append(f"{page}: {n_on_page} question cards but {n_bank} questions in the bank")
    # every page links to every other
    for page in list(PAGES.values()) + ["index.html", "mock-tests.html"]:
        h = open(os.path.join(SITE, page)).read()
        for target in ["index.html", "mock-tests.html"] + list(PAGES.values()):
            checks += 1
            if f'href="{target}"' not in h:
                bad.append(f"{page} does not link to {target}")
    return checks, bad


def mock_checks(ch):
    """Sit each paper: answer a known pattern, submit, read the score back."""
    checks = 0; bad = []
    for n in (1, 2, 3):
        qs = V.load  # noqa
        paper = []
        for subject, _ in SHAPE:
            for q in V.load(subject)[n - 1]:
                paper.append(rotate(q, 0)[1])
        ch.goto("file://" + os.path.join(SITE, f"mock-{n}.html"))
        ch.js("localStorage.clear()")
        ch.goto("file://" + os.path.join(SITE, f"mock-{n}.html"))

        checks += 1
        if ch.js("document.getElementById('gate').hidden") is not False:
            bad.append(f"mock-{n}: the instructions gate is not showing on load")
        checks += 1
        if ch.js("document.getElementById('paper').hidden") is not True:
            bad.append(f"mock-{n}: the paper is visible before Begin")

        ch.js("document.querySelector('[data-act=begin]').click()")
        time.sleep(0.4)
        checks += 1
        if ch.js("document.getElementById('paper').hidden") is not False:
            bad.append(f"mock-{n}: the paper did not open on Begin")
        checks += 1
        clock = str(ch.js("document.getElementById('clock').textContent"))
        if not re.match(r"^\d+:\d{2}:\d{2}$", clock):
            bad.append(f"mock-{n}: the clock is not running (reads {clock!r})")

        # answer the first 100 correctly and the next 10 wrongly, leave 20 blank
        right, wrong = 100, 10
        for i in range(1, right + 1):
            ch.js(f"document.querySelector('#m{i} .opt[data-k=\"{paper[i-1]}\"]').click()")
        for i in range(right + 1, right + wrong + 1):
            bad_letter = next(k for k in "ABCD" if k != paper[i - 1])
            ch.js(f"document.querySelector('#m{i} .opt[data-k=\"{bad_letter}\"]').click()")
        checks += 1
        count = ch.js("document.getElementById('count').textContent")
        if count != f"{right+wrong} / 130 answered":
            bad.append(f"mock-{n}: the progress count is wrong ({count!r})")
        checks += 1
        if ch.js("document.querySelectorAll('.qc.marked').length") != 0:
            bad.append(f"mock-{n}: questions were marked before Submit")

        ch.js("window.__c=window.confirm; window.confirm=function(){return true;}")
        ch.js("document.querySelector('[data-act=submit]').click()")
        time.sleep(0.6)
        want = right * MARKS_RIGHT + wrong * MARKS_WRONG
        got = ch.js("document.querySelector('#result p.big').textContent")
        checks += 1
        if str(want) not in str(got):
            bad.append(f"mock-{n}: scored {got!r}, expected {want}")
        checks += 1
        if ch.js("document.querySelectorAll('.qc.marked').length") != 130:
            bad.append(f"mock-{n}: not every question was marked after Submit")
        checks += 1
        if ch.js("document.querySelectorAll('.qc .sol').length") != 130:
            bad.append(f"mock-{n}: a question has no worked solution")
        checks += 1
        if ch.js("getComputedStyle(document.querySelector('.qc.marked .sol')).display") == "none":
            bad.append(f"mock-{n}: the solutions stayed hidden after marking")
        # reopening a finished paper must show the marked paper, not a fresh gate
        ch.goto("file://" + os.path.join(SITE, f"mock-{n}.html"))
        checks += 1
        if ch.js("document.getElementById('result').hidden") is not False:
            bad.append(f"mock-{n}: a finished paper did not come back marked on reload")
    return checks, bad


def main(browser=True):
    checks, bad = static_checks()
    if browser:
        ch = Chrome("file://" + os.path.join(SITE, "index.html"))
        try:
            c2, b2 = mock_checks(ch); checks += c2; bad += b2
        finally:
            ch.close()
    return checks, bad


if __name__ == "__main__":
    checks, bad = main("--no-browser" not in sys.argv)
    print(f"{checks - len(bad)}/{checks} checks passed")
    for b in bad: print("   !!", b)
    sys.exit(1 if bad else 0)
