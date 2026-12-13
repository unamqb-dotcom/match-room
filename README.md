# Match Room: install and open

1. Create a public GitHub repository called `match-room`. Unzip this package; commit and push **the contents** of the `match-room` folder to `main`. Include the hidden `.github` folder. This repo publishes scraped public match results; don't add credentials or private files.
2. In the repository, open **Settings → Pages → Build and deployment → Source → GitHub Actions**. If needed, enable Actions and allow the workflow to write repository contents. The repo's default branch must allow the workflow bot to push.
3. Open **Actions → Refresh Match Room → Run workflow**. When it succeeds, open the deployment link in the workflow, or use `https://YOUR-USERNAME.github.io/match-room/` (replace YOUR-USERNAME). Bookmark it on your phone.
4. The scheduled workflow is set for :07 and :37 UTC each hour. Those are requested run times, not a live feed or a guarantee. Check the dashboard's timestamp and the Actions tab for errors. A failed scrape does not overwrite the previous deployed report. Scheduled jobs can be delayed and public repos with no activity for 60 days can have scheduled workflows disabled.

## Add past results

The runner saves completed games it sees on the league's main Match Hub on every successful check. It does not automatically download every previous season. To seed older results, open past dates on the public league site and export rendered Match Hub text (with tabs and line breaks intact). Save one UTF-8 `.txt` file per snapshot in `history/` and commit the files. On the next refresh they are parsed, deduplicated, and included in the searchable archive and model. Historical snapshots must have dated FC round headings and Match Hub score rows. For older rounds using another layout, do not assume they will import: check the archive warnings and counts. Optionally add full URLs for historical pages using the same layout to `history/urls.txt`, then trigger a manual refresh with the backfill checkbox enabled. Blank or rejected sources do not imply zero matches. For fresh scoring runs, old unscored entries are excluded unless still present on the current Match Hub. No Betway credentials, odds scraping, bet execution or paid AI API are used.

## Ranking and testing

Players are keyed by their public handles; form and head-to-head draw rates are shrunk toward broader rates when samples are small. The app uses only earlier round dates (not same-day results) for both predictions and the walk-forward Brier score. Check sample counts and compare with the league baseline; a lower Brier score is better. This is a public results monitor, not real-time odds or a promise of profitable bets.
