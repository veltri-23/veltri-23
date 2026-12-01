#!/usr/bin/env bash
# Install the 15-minute profile refresh on this Linux machine (systemd user timer).
# Needs git, python3 and a gh login as the profile owner. Safe to run again.
set -euo pipefail
DIR="$HOME/.local/share/profile-refresh/veltri-23"
if [ ! -d "$DIR/.git" ]; then
  mkdir -p "$(dirname "$DIR")"
  git clone --quiet https://github.com/veltri-23/veltri-23.git "$DIR"
fi
git -C "$DIR" config profile-refresh.jobclone true
git -C "$DIR" fetch --quiet origin main
git -C "$DIR" reset --quiet --hard origin/main
UNITS="$HOME/.config/systemd/user"
mkdir -p "$UNITS"
install -m 644 "$DIR/refresh/profile-refresh.service" "$DIR/refresh/profile-refresh.timer" "$UNITS/"
systemctl --user daemon-reload
systemctl --user enable profile-refresh.timer
systemctl --user restart profile-refresh.timer
if ! loginctl show-user "$USER" -p Linger | grep -q '=yes'; then
  echo "Note: run 'loginctl enable-linger $USER' so the timer keeps running while you are logged out."
fi
systemctl --user list-timers profile-refresh.timer --no-pager
