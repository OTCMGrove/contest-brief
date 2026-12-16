#!/usr/bin/env python3
"""Build the static contest brief from data/*.json. Standard library only.
Usage: python3 build.py   (run from the repo root)"""
import glob, html, json, os, datetime
from email.utils import format_datetime

BASE = "https://otcmgrove.github.io/contest-brief/"
REPO = "https://github.com/OTCMGrove/contest-brief"
SITE = "PG-SER Weekly Contest Brief"

def e(s):
    return html.escape(str(s), quote=True)

def page(title, body, depth=0, desc=""):
    p = "../" * depth
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc or 'A short weekly list of coding contests, hackathons and bounties worth your time.')}">
<link rel="stylesheet" href="{p}assets/style.css">
<link rel="alternate" type="application/atom+xml" title="{e(SITE)}" href="{p}feed.xml">
</head>
<body>
<header class="top">
  <a class="brand" href="{p}index.html">{e(SITE)}</a>
  <nav><a href="{p}index.html">This week</a> <a href="{p}archive.html">Archive</a> <a href="{p}about.html">About</a> <a href="{p}feed.xml">Feed</a></nav>
</header>
<main>
{body}
</main>
<footer>
  <p>Run by Perpetual Grove (PG-SER). Independent, with no affiliate links and no paid placements. <a href="{p}about.html">About</a></p>
</footer>
</body>
</html>
"""

def contest_card(c, n):
    rows = [
        ("Prize", c["prize"]),
        ("Deadline (ET)", c["deadline"]),
        ("Cost to enter", c["cost"]),
        ("Effort", c["effort"]),
        ("Crowd", c["crowd"]),
        ("Why it's worth your time", c["why"]),
    ]
    dl = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in rows)
    return f"""<article class="card">
<h3>{n}. <a href="{e(c['url'])}" rel="noopener">{e(c['name'])}</a></h3>
<dl>{dl}</dl>
</article>"""

def issue_body(d, depth=0):
    listed = "\n".join(contest_card(c, i + 1) for i, c in enumerate(d["listed"]))
    skipped = "\n".join(
        f"<li><a href=\"{e(s['url'])}\" rel=\"noopener\">{e(s['name'])}</a>: {e(s['reason'])}</li>" for s in d["skipped"])
    watch = ""
    if d.get("watch"):
        items = "\n".join(
            f"<li><a href=\"{e(s['url'])}\" rel=\"noopener\">{e(s['name'])}</a>: {e(s['note'])}</li>" for s in d["watch"])
        watch = f"""<section>
<h2>Worth a look, with a catch</h2>
<p class="muted">These pay cash and are free to enter, but each has a condition or a heavy requirement. Check the rules before you start.</p>
<ul class="plain">{items}</ul>
</section>"""
    return f"""<h1>{e(d['title'])}</h1>
<p class="muted">Checked {e(d['checked'])}. Deadlines are shown in US Eastern Time (ET).</p>
<p>{e(d['summary'])}</p>
<section>
<h2>Worth your time this week ({len(d['listed'])})</h2>
{listed}
</section>
<section>
<h2>Skipped, and why ({len(d['skipped'])})</h2>
<ul class="plain">{skipped}</ul>
</section>
{watch}
<section class="note">
<p>Prizes, dates and counts come from each contest's own public page on the check date. Rules can change, so read the official page before you enter. Crowd levels are our rough judgment. Spot a mistake? <a href="{REPO}/issues">Open a GitHub issue</a>.</p>
</section>"""

def main():
    files = sorted(glob.glob("data/*.json"))
    issues = [json.load(open(f, encoding="utf-8")) for f in files]
    issues.sort(key=lambda d: d["published"], reverse=True)
    if not issues:
        raise SystemExit("no data files")
    os.makedirs("issues", exist_ok=True)
    latest = issues[0]
    open("index.html", "w", encoding="utf-8").write(
        page(f"{SITE}: {latest['title']}", issue_body(latest), 0))
    for d in issues:
        open(f"issues/{d['issue']}.html", "w", encoding="utf-8").write(
            page(f"{SITE}: {d['title']}", issue_body(d, 1), 1))
    rows = "\n".join(
        f"<li><a href=\"issues/{e(d['issue'])}.html\">{e(d['title'])}</a> <span class=\"muted\">({len(d['listed'])} listed, {len(d['skipped'])} skipped)</span></li>"
        for d in issues)
    open("archive.html", "w", encoding="utf-8").write(page(
        f"{SITE}: Archive", f"<h1>Archive</h1>\n<ul class=\"plain\">{rows}</ul>"))
    about = f"""<h1>About</h1>
<p>The {e(SITE)} is a short weekly list of coding contests, hackathons and bounties that are <strong>free to enter</strong>, <strong>pay real cash</strong>, and <strong>aren't overcrowded</strong>. For each one we give the prize, the deadline in Eastern Time, the effort, a rough crowd level, and one line on why it is worth your time.</p>
<p>The part we care about most is the <strong>\"Skipped, and why\"</strong> list: contests that are unpaid, cost money to enter, look scammy, or are so crowded that the odds are poor. Big free lists already exist. Our aim is the judgment on top.</p>
<h2>Who runs it</h2>
<p>It is run by <strong>Perpetual Grove (PG-SER)</strong>, an independent software engineering and research project. We enter some contests ourselves, and we use the same checks for our own entries.</p>
<h2>How we pick</h2>
<ul>
<li>Only contests whose deadline is still ahead, checked on the contest's own public page.</li>
<li>Only $0 to enter. No entry fees, deposits or staking.</li>
<li>Cash prizes only. Credits, gadgets and tokens don't count as cash.</li>
<li>We leave out contests that need paid promotion or social-media posting to qualify.</li>
<li>If we can't check a prize or a date, we leave it out.</li>
</ul>
<h2>Independence</h2>
<p>No affiliate links, no sponsored listings, no paid placements. Links go straight to the contest pages.</p>
<h2>Follow and contact</h2>
<p>Follow new issues with the <a href="feed.xml">Atom feed</a>. No sign-up needed. Questions or corrections: <a href="{REPO}/issues">open an issue on GitHub</a>.</p>
<p class="muted">This is a free test. Nothing here is financial or legal advice.</p>"""
    open("about.html", "w", encoding="utf-8").write(page(f"{SITE}: About", about))

    entries = []
    for d in issues:
        dt = datetime.datetime.fromisoformat(d["published"] + "T12:00:00+00:00")
        link = f"{BASE}issues/{d['issue']}.html"
        content = issue_body(d, 1)
        entries.append(f"""  <entry>
    <title>{e(d['title'])}</title>
    <link href="{e(link)}"/>
    <id>{e(link)}</id>
    <updated>{dt.strftime('%Y-%m-%dT%H:%M:%SZ')}</updated>
    <summary>{e(d['summary'])}</summary>
    <content type="html">{e(content)}</content>
  </entry>""")
    upd = datetime.datetime.fromisoformat(latest["published"] + "T12:00:00+00:00").strftime('%Y-%m-%dT%H:%M:%SZ')
    feed = f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>{e(SITE)}</title>
  <link href="{BASE}"/>
  <link rel="self" href="{BASE}feed.xml"/>
  <id>{BASE}</id>
  <updated>{upd}</updated>
  <author><name>Perpetual Grove (PG-SER)</name></author>
{chr(10).join(entries)}
</feed>
"""
    open("feed.xml", "w", encoding="utf-8").write(feed)
    open(".nojekyll", "w").write("")
    print(f"built {len(issues)} issue(s); latest {latest['issue']}")

if __name__ == "__main__":
    main()
