# Google Flights with Playwright

Checked Nov 2026.

## Search URL

```
https://www.google.com/travel/flights?q=Flights%20to%20<TO>%20from%20<FROM>%20on%20YYYY-MM-DD%20one%20way%202%20adults%20<Airline>&curr=<CURRENCY>&hl=en&gl=<MARKET>
```

- `<FROM>` / `<TO>`: IATA codes (CDG, HND, JFK…). Add the airline name (`Air%20France`, `Japan%20Airlines`) as `<Airline>` to filter, or drop it.
- `YYYY-MM-DD` is the departure date.
- `<CURRENCY>` is the three-letter code of the currency the user pays in (`EUR`, `USD`, `JPY`…), and `<MARKET>` is the two-letter code of the country they book from, usually where they live (`ES`, `US`, `JP`…). Ask the user when you can't tell.
- `hl=en` keeps the parsing stable; `curr` sets the currency; `gl` sets the market (prices can differ by market).

Example, for a user in Spain who pays in euros and flies from Paris to Tokyo with any airline:

```
https://www.google.com/travel/flights?q=Flights%20to%20HND%20from%20CDG%20on%202027-03-09%20one%20way%202%20adults&curr=EUR&hl=en&gl=ES
```

## Consent page

The first visit may land on a consent page. Click "Reject all" (or "Tout refuser"); it navigates, so wait for the page to load again before evaluating.

## Reading results

Each result is an `li`. One `browser_evaluate` is enough:

```js
() => [...document.querySelectorAll('li')]
  .map(l => l.innerText.replace(/\s+/g, ' '))
  .filter(t => /\d{1,2}:\d{2}/.test(t)) // departure time, works in any currency
  .slice(0, 8)
  .map(t => t.slice(0, 160))
  .join('\n')
```

With `curr=EUR`, for example, a row reads like `9:50 AM – 6:50 AM+1 Air France 13 hr CDG–HND Nonstop … €1,275`. The price is for all travellers in the query.

## Price insights

The "typical price" panel is behind a button with `aria-label="More details"`. Click it (`document.querySelectorAll('button')` → match the aria-label), then read text such as "usually cost between €1,050–1,500" and "€1,110 is typical / low / high". Google does not show a price-history chart for every route; when it is missing, there is no history to read.

## Pitfalls

- Prices are for **all travellers** in the query, not per person.
- The page localises to the network's country; always force `hl` and `curr` in the URL.
- Multi-city pricing on Google can be absurd (several times the real fare); price the legs as one-ways and compare multi-city on the airline's site.
- Checked bags are often not shown; treat bags as unverified until the airline's fare page.

- Several fares can share a departure time (different connections at the hub); match on departure time **and** duration/layover.
- Google sometimes suggests a cheaper nearby date in a banner ("Thu, Mar 4 – €1,090"); report it, but check it against the user's work days.
- Close the browser and delete `.playwright-mcp/` in the working directory when done.
