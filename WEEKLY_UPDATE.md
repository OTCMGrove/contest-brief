# Lean weekly update plan

Goal: one new issue a week, built from what the scanner already writes, in a few small steps.

## When
Once a week, right after a scanner run (for example Wednesday morning, after the 8 AM ET scan). Doing it right after a scan means the backlog is fresh and nothing needs to be researched again.

## Steps
1. **Read one file.** Open the scanner's backlog, `/workspace/stream1/post_reset_backlog.md` (plus the newest sweep section of `discovered_platforms.md` for rejects). Don't start new research.
2. **Copy last week.** `cp data/<last>.json data/<new YYYY-Www>.json`. Update `issue`, `title`, `published` and `checked`.
3. **Edit the three lists.**
   - Remove anything whose deadline has passed.
   - Update crowd counts that the scanner re-checked (for example "X teams").
   - Add a new contest only if the backlog says it is free, pays cash, and isn't crowded.
   - Move contests that fail those tests into "Skipped, and why", with a short reason (unpaid, pay-to-enter, scammy, too crowded).
4. **Check only what changed.** Open the contest page for each new or changed entry and confirm the prize and deadline. Drop anything you can't confirm. Unchanged entries keep last week's checked facts.
5. **Build and check.** `python3 build.py && python3 check.py`. Fix anything it reports.
6. **Publish.** `git add -A && git commit -m "Issue <YYYY-Www>" && git push`. GitHub Pages updates in about a minute. Confirm the live page shows the new issue.

## Keeping usage low
- No new research: the scanner already gathers contests three times a day.
- Only the data file changes; `build.py` regenerates every page.
- Only new or changed links get re-read by hand.
- `check.py` does the link, date and format checks automatically.
- Readers are counted with GitHub's own repo traffic stats (Insights > Traffic). No third-party trackers and no extra accounts.

## Judging the test after 3 weeks
Look at GitHub traffic (views and unique visitors, which GitHub keeps for 14 days, so note them weekly) and any GitHub issues opened. If almost nobody visits or returns, drop it.
