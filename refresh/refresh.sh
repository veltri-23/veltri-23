#!/usr/bin/env bash
# Refresh the profile stats and push them to GitHub. Run by profile-refresh.timer.
# It runs from a clone used only by this job: every run discards local changes and
# starts from GitHub's main, so a failed or interrupted run cannot leave it stuck.
set -euo pipefail

main() {
  cd "$(dirname "$(readlink -f "$0")")/.."
  # The reset below would destroy work in a normal checkout; install.sh marks the job clone.
  if [ "$(git config --get profile-refresh.jobclone || true)" != true ]; then
    echo "Refusing to run: this is not the job clone made by refresh/install.sh." >&2
    exit 1
  fi
  export PYTHONDONTWRITEBYTECODE=1
  git fetch --quiet origin main
  git reset --quiet --hard origin/main
  git clean -fdq

  python3 scripts/update_profile.py
  python3 scripts/update_profile.py --validate-changes

  git add -- README.md data/profile-stats.json assets/work-log.svg assets/work-log-mobile.svg \
    assets/lifetime.svg assets/lifetime-mobile.svg
  if git diff --cached --quiet; then
    echo "No changes."
  else
    # Not the owner's identity: commits under the owner's email would count as
    # contributions and feed back into the stats.
    git -c user.name='Profile refresh' -c user.email='profile-refresh@veltri-lab.invalid' \
      commit --quiet -m 'chore: refresh workshop activity and contribution status'
    git push --quiet origin HEAD:main
    echo "Published $(git rev-parse --short HEAD)"
  fi

  # Heartbeat for the "Stats freshness" workflow, which alerts when this goes stale.
  gh variable set PROFILE_REFRESH_LAST_RUN --body "$(date -u +%Y-%m-%dT%H:%M:%SZ)" -R veltri-23/veltri-23
}

# Read the whole file before running: the reset above can rewrite this script mid-run.
main "$@"
exit
