# Booking.com with Playwright

Checked Nov 2026. Booking has no usable MCP; drive www.booking.com with the Playwright MCP. Prices load with JavaScript, so `fetch` + `DOMParser` of a page returns no prices — always navigate.

## Search

```
https://www.booking.com/searchresults.fr.html?ss=<Area>%2C+<City>
  &checkin=YYYY-MM-DD&checkout=YYYY-MM-DD
  &group_adults=2&no_rooms=1&group_children=0
  &selected_currency=<CURRENCY>
  &nflt=<filters>
```

- `<Area>` and `<City>` are the neighbourhood and the city to search.
- `YYYY-MM-DD` is the check-in date after `checkin` and the check-out date after `checkout`.
- `<CURRENCY>` is the three-letter code of the currency the user pays in (`EUR`, `USD`, `JPY`…). Ask the user when you can't tell.
- `<filters>` is built from the table below.

Example, for a user who pays in euros and wants a hotel rated 8+ in Ari, Bangkok:

```
https://www.booking.com/searchresults.fr.html?ss=Ari%2C+Bangkok&checkin=2027-02-01&checkout=2027-02-08&group_adults=2&no_rooms=1&group_children=0&selected_currency=EUR&nflt=review_score%3D80%3Bht_id%3D204
```

`nflt` filters, joined with `%3B` (`;`), each written `key%3Dvalue`:

| Filter | Meaning |
|---|---|
| `review_score%3D90` / `%3D80` | rating 9+ / 8+ |
| `ht_id%3D201` | apartments |
| `ht_id%3D204` | hotels |
| `class%3D4` / `class%3D5` | 4 / 5 stars |
| `hotelfacility%3D4` | pets allowed (checked Dec 2026); not for an assistance dog |

Example — hotels rated 8+: `nflt=review_score%3D80%3Bht_id%3D204`. Confirm a filter took effect by checking the "N établissements trouvés" header changed; if not, the code may have moved — open the filter panel once and read the URL after ticking it.

- Use the **default sort**. Sorting by price surfaces hostels and rooms with shared bathrooms.
- Card selectors: `[data-testid="property-card"]` → `[data-testid="title"]`, `[data-testid="price-and-discounted-price"]` (the **total** for the dates, taxes usually included — check for "+ taxes et frais"), `[data-testid="review-score"]`, `[data-testid="recommended-units"]` (room/unit type, bed, kitchen). Normalise whitespace before parsing prices.
- Collect title, link (`a[data-testid="title-link"]`, strip query string), total, rating, unit text.

## Property page

```
https://www.booking.com/hotel/<cc>/<slug>.fr.html?checkin=…&checkout=…&group_adults=2&no_rooms=1&selected_currency=<CURRENCY>
```

Take `<cc>` and `<slug>` from the property link collected in the search, and keep the same dates and `<CURRENCY>`. Booking may redirect to `.en-gb.html`; prices stay in `<CURRENCY>`. Wait ~5 s, then read the room table:

```js
[...document.querySelectorAll('#hprt-table tbody tr')].map(r => r.innerText.replace(/\s+/g, ' ').slice(0, 260))
```

Room-type rows come first ("Standard Twin Room with Private Hot Spring …"), followed by one row per rate: total price, board ("Very good breakfast included"), cancellation ("Free cancellation before 9 February 2027"), payment ("No prepayment needed"). Report the cheapest **refundable** rate and the cheapest overall, per room type the user cares about. Each rate row also says **when it is paid**: "Aucun prépaiement requis - Payez sur place" (nothing before the stay; Booking keeps the card as a guarantee and the property may pre-authorise it), "Payez en ligne" (charged at booking), or "Partiellement remboursable". Report it with the price — users often want to lock a rate now and pay later.

For apartments, check the facilities list for kitchen, washing machine and desk — Booking's "apartment" can be a studio with a kitchenette.

**Pets:** the filter only says that pets are accepted in some form. Read the "Pets" line of the house rules ("allowed on request. Charges may be applicable") and the property's important information, where the amount often is ("EUR 30 per pet, per day"). Multiply it by pets and nights and add it to the total; if no amount is given, say so and list it as a question for the property.

## Pitfalls

- **Bot challenge:** sometimes the page returns a challenge or 0 results. Retry once, then simplify the query (`ss=<City>` only, fewer filters).
- **Weekend nights** cost more in many hotels: a 3-night stay including a Saturday can be 20 % above the same length mid-week. Mention it when the user has flexible dates.
- **Genius discounts** only show when logged in; prices you see are without them. If the user has a Genius level, say the logged-in price may be lower on badged properties.
- Prices are a snapshot; flash sales ("Offre à durée limitée") can vanish within days.
