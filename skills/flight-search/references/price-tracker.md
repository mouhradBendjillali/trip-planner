# Price tracker

`scripts/track.py` (Python 3 stdlib) and `scripts/run.sh` track the price of exact flights on Kiwi and notify on drops. Data lives in a folder the user picks (default `~/flight-tracker`):

```
~/flight-tracker/
  routes.json    flights to track (copy scripts/routes.example.json)
  prices.csv     one row per flight per run
  logs/track.log output of each run
```

## routes.json

| Field | Meaning |
|---|---|
| `id` | unique key, e.g. `CDG-TYO-0309` |
| `label` | shown in the log and notifications |
| `flyFrom`, `flyTo` | IATA code or city |
| `date` | `dd/mm/yyyy` |
| `depart` | local departure `YYYY-MM-DDTHH:MM` of the exact flight to follow |
| `airline` | optional IATA airline filter, e.g. `QR` |
| `adults`, `currency` | default `2`, `EUR` |
| `no_self_transfer` | `true` to exclude separate-ticket connections |

Each run records the price of the flight leaving at `depart` and the cheapest flight that day (`cheapest_any_time`). You can add rows by hand with `source=google` to keep Google Flights readings in the same history.

## Run once

```bash
sh scripts/run.sh ~/flight-tracker
```

A price at least 20 below its previous lowest Kiwi reading prints a `DROP` line and sends a notification (`TRACKER_DROP=30` to change the threshold). A failed run also notifies.

## Schedule (ask the user first)

**macOS (launchd)**, e.g. 4 times a day — save as `~/Library/LaunchAgents/<label>.plist`, then `launchctl bootstrap gui/$(id -u) <path>`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>local.flight-tracker</string>
  <key>ProgramArguments</key>
  <array><string>/bin/sh</string><string>/ABSOLUTE/PATH/scripts/run.sh</string><string>/Users/YOU/flight-tracker</string></array>
  <key>StartCalendarInterval</key>
  <array>
    <dict><key>Hour</key><integer>9</integer><key>Minute</key><integer>5</integer></dict>
    <dict><key>Hour</key><integer>13</integer><key>Minute</key><integer>5</integer></dict>
    <dict><key>Hour</key><integer>17</integer><key>Minute</key><integer>5</integer></dict>
    <dict><key>Hour</key><integer>21</integer><key>Minute</key><integer>5</integer></dict>
  </array>
  <key>StandardErrorPath</key><string>/Users/YOU/flight-tracker/logs/launchd.err</string>
</dict>
</plist>
```

A Mac asleep at run time runs the job on wake; a Mac that is off skips it. Stop with `launchctl bootout gui/$(id -u)/local.flight-tracker`.

**Linux (cron)**: `5 9,13,17,21 * * * /bin/sh /ABSOLUTE/PATH/scripts/run.sh $HOME/flight-tracker`

The script path changes when a plugin updates; copying `scripts/` into the data folder keeps the schedule stable.

## Reading the history

Kiwi readings are noisy (±30–40 €, rare outliers). Look at the trend over several days, and confirm any drop on Google Flights or the airline's site before booking. When a flight is booked, remove it from `routes.json`.
