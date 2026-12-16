# PG-SER Weekly Contest Brief

A short weekly list of coding contests, hackathons and bounties that are free to enter, pay real cash, and aren't overcrowded, plus what we skipped and why.

Live site: https://otcmgrove.github.io/contest-brief/

Run by Perpetual Grove (PG-SER). Independent, no affiliate links.

## Layout

- `data/YYYY-Www.json`: one file per weekly issue. This is the only thing edited each week.
- `build.py`: builds `index.html`, `issues/*.html`, `archive.html`, `about.html` and `feed.xml` from the data files. Python standard library only.
- `assets/style.css`: styles.

## Weekly update

1. Copy the latest `data/*.json` to the new week's file name.
2. Update titles, dates, and the listed / skipped / watch entries from the scanner's backlog.
3. Check every link and prize on the contest's own page. Drop anything you can't verify or whose deadline has passed.
4. Run `python3 build.py` and `python3 check.py`, then commit and push. GitHub Pages redeploys by itself.

See `WEEKLY_UPDATE.md` for the lean update plan.

## License

MIT
