#!/bin/sh
# Runs track.py, appends the output to <data dir>/logs/track.log, and sends a
# desktop notification on a price drop or a failed run (macOS or Linux).
# Usage: run.sh [data dir]   (default: $TRACKER_DIR, else ~/flight-tracker)
DIR="${1:-${TRACKER_DIR:-$HOME/flight-tracker}}"
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$DIR/logs"
out=$(python3 "$HERE/track.py" "$DIR" 2>&1)
rc=$?
{ echo "=== $(date '+%Y-%m-%d %H:%M')"; echo "$out"; } >> "$DIR/logs/track.log"

notify() {
  if command -v osascript >/dev/null 2>&1; then
    osascript -e "display notification \"$(printf '%s' "$2" | tr -d '"')\" with title \"$1\" sound name \"Glass\""
  elif command -v notify-send >/dev/null 2>&1; then
    notify-send "$1" "$2"
  fi
}

if [ $rc -ne 0 ]; then
  notify "Flight tracker" "Run failed, see $DIR/logs/track.log"
  exit $rc
fi
drops=$(printf '%s\n' "$out" | grep '^DROP ' | sed 's/^DROP //')
[ -n "$drops" ] && notify "📉 Flight price drop" "$drops"
exit 0
