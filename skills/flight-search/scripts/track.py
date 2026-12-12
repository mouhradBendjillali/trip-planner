#!/usr/bin/env python3
"""Flight price tracker: queries the public Kiwi.com MCP server for each route in
<data dir>/routes.json, appends the price of the exact flight to prices.csv, and
prints the change since the last check and the lowest price seen. A price at
least DROP below the previous low also prints a "DROP" line.

Usage: python3 track.py [data dir]   (default: $TRACKER_DIR, else ~/flight-tracker)"""
import csv
import datetime as dt
import json
import os
import pathlib
import sys
import urllib.request

HERE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else
                    os.environ.get("TRACKER_DIR", pathlib.Path.home() / "flight-tracker")).expanduser()
CSV = HERE / "prices.csv"
DROP = float(os.environ.get("TRACKER_DROP", 20))
FIELDS = ["checked_at", "source", "route_id", "price_eur", "cheapest_any_time_eur", "note"]


def kiwi_search(args):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": "search-flight", "arguments": args}}).encode()
    req = urllib.request.Request("https://mcp.kiwi.com", data=body, headers={
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read().decode()
    data = next(json.loads(line[6:]) for line in raw.splitlines() if line.startswith("data: "))
    result = data["result"]
    return result.get("structuredContent") or json.loads(result["content"][0]["text"])


def check(route):
    args = {"flyFrom": route["flyFrom"], "flyTo": route["flyTo"], "departureDate": route["date"],
            "adults": route.get("adults", 2), "currency": route.get("currency", "EUR")}
    if route.get("airline"):
        args["select_airlines"] = route["airline"]
    if route.get("no_self_transfer"):
        args["allow_self_transfer"] = False
    itineraries = kiwi_search(args)["itineraries"]
    exact = [i["price"] for i in itineraries if i["outbound"]["departureTime"].startswith(route["depart"])]
    any_time = [i["price"] for i in itineraries]
    return (min(exact) if exact else None), (min(any_time) if any_time else None)


def history():
    if not CSV.exists():
        return []
    with CSV.open() as f:
        return list(csv.DictReader(f))


def main():
    routes = json.loads((HERE / "routes.json").read_text())
    rows = history()
    now = dt.datetime.now().isoformat(timespec="minutes")
    new_rows = []
    for route in routes:
        try:
            price, cheapest = check(route)
            note = "" if price is not None else "flight not found"
        except Exception as e:  # keep going for the other routes
            price, cheapest, note = None, None, f"error: {e}"
        new_rows.append({"checked_at": now, "source": "kiwi", "route_id": route["id"],
                         "price_eur": price, "cheapest_any_time_eur": cheapest, "note": note})

        past = [float(r["price_eur"]) for r in rows
                if r["route_id"] == route["id"] and r["source"] == "kiwi" and r["price_eur"]]
        line = f"{route['label']}: "
        if price is None:
            line += note
        else:
            line += f"{price:.0f} {route.get('currency', 'EUR')}"
            if past:
                delta = price - past[-1]
                line += f" ({delta:+.0f} vs last check, lowest {min(past + [price]):.0f})"
        print(line)
        if price is not None and past and price <= min(past) - DROP:
            print(f"DROP {route['label']}: {price:.0f} (previous low {min(past):.0f})")

    write_header = not CSV.exists()
    with CSV.open("a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if write_header:
            writer.writeheader()
        writer.writerows(new_rows)


if __name__ == "__main__":
    sys.exit(main())
