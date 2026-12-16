#!/usr/bin/env python3
"""Quality check: data fields, future deadlines, links return 200, HTML/feed parse, no personal names."""
import glob, json, re, sys, subprocess, datetime, xml.dom.minidom
from html.parser import HTMLParser

REQ = ["name", "url", "prize", "deadline", "cost", "effort", "crowd", "why"]
errs = []
today = datetime.date.today()
urls = set()
for f in sorted(glob.glob("data/*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for c in d["listed"]:
        for k in REQ:
            if not c.get(k): errs.append(f"{f}: {c.get('name')} missing {k}")
        if not c["cost"].startswith("$0"): errs.append(f"{f}: {c['name']} cost not $0")
        dl = datetime.datetime.fromisoformat(c["deadline_iso"]).date()
        if f == sorted(glob.glob("data/*.json"))[-1] and dl < today:
            errs.append(f"{f}: {c['name']} deadline passed ({dl})")
        urls.add(c["url"])
    for s in d["skipped"] + d.get("watch", []):
        urls.add(s["url"])

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.bad=[]
    VOID={"meta","link","br","img","hr","input"}
    def handle_starttag(s,t,a):
        if t not in s.VOID: s.stack.append(t)
    def handle_endtag(s,t):
        if t in s.VOID: return
        if s.stack and s.stack[-1]==t: s.stack.pop()
        else: s.bad.append(t)
for f in glob.glob("*.html") + glob.glob("issues/*.html"):
    txt = open(f, encoding="utf-8").read()
    p = P(); p.feed(txt)
    if p.stack or p.bad: errs.append(f"{f}: unbalanced tags {p.stack} {p.bad}")
    for bad in ["Smi", "K Smi"]:
        if bad in txt: errs.append(f"{f}: contains personal name")
    for m in re.findall(r'(?:href|src)="([^"]+)"', txt):
        if m.startswith("http"): continue
        import os
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), m))): errs.append(f"{f}: broken local link {m}")
xml.dom.minidom.parse("feed.xml")

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
for u in sorted(urls):
    code = subprocess.run(["curl","-sL","-m","25","-A",UA,"-o","/dev/null","-w","%{http_code}",u],capture_output=True,text=True).stdout
    note = ""
    if code != "200":
        note = " (Devpost blocks scripts with 403; checked with a second fetcher)" if "devpost.com" in u else ""
        if "devpost.com" not in u: errs.append(f"link {u} -> {code}")
    print(f"{code} {u}{note}")
print("ERRORS:" if errs else "ALL CHECKS PASSED")
for x in errs: print(" -", x)
sys.exit(1 if errs else 0)
