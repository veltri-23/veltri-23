# Updating the workshop profile

The profile uses checked-in images and aggregate GitHub data. The updater changes only designated README blocks, the data snapshot and four stats images. The masthead, conveyor artwork and personal copy are preserved.

## Run locally

With GitHub CLI authenticated as `veltri-23` and authorized to read the relevant private repositories:

```sh
python -m unittest discover -s tests -v
python scripts/update_profile.py
git diff --check
```

Only commit `README.md`, `data/profile-stats.json`, `assets/work-log*.svg` and `assets/lifetime*.svg` after reviewing the diff. When data is unchanged, the updater retains the previous timestamp and produces no timestamp-only commit. `build_readme.py` delegates to the new updater; the legacy `readme_overrides.json` is unused.

## Run on a schedule
Veltri Lab owns the schedule: a systemd user timer runs `refresh/refresh.sh` every 15 minutes, from a clone used only by that job (`~/.local/share/profile-refresh/veltri-23`). It uses the owner gh login there, which can count private and organization work, so no token is stored in GitHub. Commits come from `Profile refresh <profile-refresh@veltri-lab.invalid>`, never the owner, so they do not count as contributions.

Install or update on a Linux machine with git, python3 and a gh login as the owner: `bash refresh/install.sh`. The installed timer files are copies, so rerun it after changing them. `refresh.sh` only runs in the clone `install.sh` marks, because each run resets that clone to GitHub. Check it with `systemctl --user list-timers profile-refresh.timer` and `journalctl --user -u profile-refresh`.

Each successful run stamps the Actions variable `PROFILE_REFRESH_LAST_RUN`. The `Stats freshness` workflow checks it every 6 hours and fails, which emails the owner, after 12 hours without a successful run. The gh login sits in the desktop keyring, so after a reboot refreshes wait until the owner logs in on Veltri Lab.

`Update workshop profile` is manual only. It needs `PROFILE_STATS_TOKEN`; a token limited to the owner's repositories cannot see organization work and fails with an incomplete-search error.

## What the numbers mean

- Contributions: daily contribution-calendar totals across the account's GitHub contribution years, including anonymized private activity already shared on the public profile.
- Merged PRs: PRs authored by this account, across public and private repositories, including owned repositories.
- Commits: GitHub-indexed authored commits across public and private repositories accessible to the owner's credential. This does not claim every local or non-indexed branch commit.
- Upstream: the separately labeled public contribution section excludes repositories owned by this account. Direct merges and curated release credits are separate.

Only aggregate counts are retained for private activity. The public snapshot contains public upstream PR metadata, not private repository names, private PR titles or private commit messages. Curated release credits require evidence in `data/credited-releases.json`.

Calendar parsing, incomplete API responses and inconsistent totals fail the refresh before output files are written. Retain the last valid snapshot on failures. GitHub indexing, scheduled execution and image caching can lag; this profile does not guarantee instant updates on each page view.
