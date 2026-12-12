# Kiwi.com MCP

Public server: `https://mcp.kiwi.com` (no key). Tool: `search-flight`.

## Useful arguments

| Argument | Use |
|---|---|
| `flyFrom`, `flyTo` | IATA code or city name ("Tokyo" covers NRT and HND) |
| `departureDate` | `dd/mm/yyyy`; `departureDateFlexDays` (± up to 10) or `departureDateTo` for a range |
| `returnDate` | for return trips; omit for one-way |
| `adults`, `children`, `infants` | travellers |
| `adults_hold_bags` | e.g. `[1, 1]` to price one checked bag each |
| `cabinClass` | `M` economy, `W` premium economy, `C` business, `F` first |
| `select_airlines` / `exclude_airlines` | comma-separated IATA airline codes |
| `max_sector_stopovers`, `stopover_from`, `stopover_to` | number and length (hours) of layovers |
| `exclude_stopover_airports` / `_countries` | avoid connections |
| `dtime_from`, `dtime_to`, `atime_from`, `atime_to` | departure / arrival hour windows (local) |
| `fly_days` | allowed weekdays, `0`=Sun … `6`=Sat |
| `allow_self_transfer` | `false` for protected connections only |
| `allow_overnight_stopovers` | `false` to avoid night layovers |
| `currency`, `sort` | `EUR`; `price`, `duration`, `quality` |

Each itinerary has `price`, `bookingUrl`, `baggage`, and `outbound` / `inbound` legs with `route`, local `departureTime` / `arrivalTime`, `segments` (carrier, flight number).

## Calling it without an agent

The server answers stateless JSON-RPC over HTTP, which is what `scripts/track.py` does:

```bash
curl -s https://mcp.kiwi.com \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search-flight","arguments":{"flyFrom":"CDG","flyTo":"Tokyo","departureDate":"09/03/2027","adults":1,"currency":"EUR"}}}'
```

The reply is server-sent events: take the `data: ` line, parse it, and read `result.structuredContent` (or `result.content[0].text` as JSON).

## Caveats

- Prices move by 30–40 € between two calls, and occasionally show an outlier (e.g. +1 000 € for one reading). Read trends over several days and confirm on Google Flights or the airline's site.
- Kiwi prices can be higher or lower than the airline's own for the same flight; the airline's site is the reference for paying.
- Kiwi may combine separate tickets (self-transfer). Set `allow_self_transfer: false` for long-haul legs.
