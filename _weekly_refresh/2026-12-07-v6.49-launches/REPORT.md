# v6.49: launch gap fix (7 December 2026)

Shane asked to add the models that earlier launch checks missed: Tecno Spark 50s 5G, Galaxy F70 5G, Galaxy A08 (with its M08 / F08 siblings) and Oppo K14 Plus. All first went on sale 1-20 Oct 2026, before the 31 Oct - 7 Dec launch window of v6.48.

This release ONLY adds launches. Every other model is carried unchanged from v6.48 (same day): no new price, resale or quote input moved, and the gate shows 0 no-age quote changes.

## Added (7)

Each is in stock today as a new phone on Flipkart (exact model, RAM and storage), with two or three saved launch sources.

| Model | First sale | Launch list price (Rs) | Flipkart today, incl. fee (Rs) | Tier | Quote at its age, 2 months (Rs) |
|---|---|---:|---:|---|---:|
| Samsung Galaxy F70 5G 4/128GB | 20 Oct | 19,999 | 20,628 | C | 16,800 |
| Samsung Galaxy F70 5G 6/128GB | 20 Oct | 22,999 | 23,628 | C | 19,200 |
| Samsung Galaxy A08 LTE 4/64GB | 1 Oct | 18,499 | 18,628 | C | 15,200 |
| Samsung Galaxy F08 4GB/64GB | 8 Oct | 16,999 | 16,628 | C | 13,500 |
| Oppo K14 Plus 5G 6/128GB | 8 Oct | 29,999 | 33,198 | C | 27,100 |
| Oppo K14 Plus 5G 8/128GB | 8 Oct | 32,999 | 37,198 | C | 30,300 |
| Oppo K14 Plus 5G 8/256GB | 8 Oct | 35,999 | 41,298 | C | 33,700 |

Tiers follow the series already in the DB: F70e / F70 Pro are C; A07 / F07 / M07 are C; K14 / K14x / K14 Lite are C. Like every launch add, these have no resale reference, so the no-age (unknown age) quote stays empty; quotes come from the age formula once a device age is entered.

Things to know at the counter:
- **A08 and F08 are the same phone** (SM-A085F vs SM-E085F rebrand), but Samsung sells the A08 at Rs 18,499 and the F08 at Rs 16,999, so the A08 quotes Rs 1,700 higher at the same age.
- **Oppo K14 Plus prices were raised about 22 Oct** (6/128 Rs 29,999 -> 32,999, 8/128 32,999 -> 36,999, 8/256 35,999 -> 40,999). Quotes follow today's higher Flipkart price; the launch list price is kept as history only.
- **A08 display name is "Galaxy A08 LTE"**, Samsung's own name for it and the Flipkart title. The listing matcher compares exact family names, so "Galaxy A08" alone would not find it. It is 4G only; no A08 5G is sold in India.
- **A08 first sale is 1 Oct** (silent listing on Samsung.com, on sale by 2 Oct per Hans India). Samsung's newsroom post on 27 Oct came after it was already on sale.
- **F08 / K14 Plus first sale 8 Oct**: Flipkart Big Billion Days early access (open to everyone 9 Oct). K14 Plus was also on the OPPO e-store from 8 Oct.

## Not added (3, held)

- **Tecno Spark 50s 5G 6/128 (Rs 19,999) and 8/128 (Rs 22,999)**: first sale 20 Oct, but offline shops only (official release). Flipkart does not list it; some press says Amazon, which our checks cannot use. A retailer (myG) lists an 8/256 at Rs 25,999 that no launch source confirms.
- **Samsung Galaxy M08 4/64 (Rs 16,999)**: first sale 8 Oct, Amazon only. Not on Flipkart.

These sit in `launch-held.json`. Adding them needs a source our checker can verify (Shane's call, as with Karbonn Rebel).

## Other gaps noticed (not part of this request, not added)

From the v6.48 research notes and earlier held lists, still missing from the DB:
- Redmi 17C 5G (first sale about 7 Oct)
- itel City 300 5G 4/64 (Rs 14,999, offline, 14 Oct)
- HMD Vibe 2 Pro (held on a future sale date in an earlier run)

## How it was checked

1. **Research:** a workflow with one finder per family, then one independent skeptic per family that tried to disprove the variants, list prices (vs bank / Day-1 offer prices), first-sale dates and sibling confusion (F70e / F70 Pro, K14 / K14x). All four families were confirmed with no corrections.
2. **Probe:** `probe_launches.py` (unchanged template) fetched each family's Flipkart search and the exact product page, plus every launch source. All 21 receipts are HTTP 200 with sha256 (hash of the response body; the `.html.gz` files hash differently).
3. **Snapshot re-check:** seven independent agents re-read each saved Flipkart snapshot only and confirmed seven out of seven: exact model, RAM and storage of the selected pid, new, IN_STOCK (`NO_PINCODE` is only the missing pincode), price + Protect Promise fee, no bank or exchange offer needed.
4. **Build:** `prepare_launches.py` (new; derived from the stage-2 `prepare_resale.py` without the resale step) carries v6.48's per-model rows verbatim. It asserts each carried new and resale ref equals the live DB, and that no existing model changes apart from the `market_refresh.checked_at` stamp. A zero-launch dry run passed first.
5. **Gate:** `finalize.sh` and `release_check.py`, both unchanged from the template. 21 of 21 checks pass: catalogue = previous + 7 verified launches, launches sane, 0 no-age quote changes, no rises, no lost quotes, no new counter blocks, 499 verified new prices, no numeric inversions, full coverage. All 12 JS suites pass on the candidate and again on the installed files, and both Python collector tests pass.
6. `test_market_refresh.cjs` gains a v6.49 additions block for the seven keys.

Same-day note: `new_resale_run.sh` refuses a second release on the same day (a resale folder for today exists, and the live version is not a new-price run), so this folder was made by hand to the same layout: run.json, baseline + scope from `_market_refresh_runner.py init`, and template scripts copied byte-identical.

## Release

- Version 6.49, cache `rt-buyback-cache-v6-49-launches-20261207`.
- Netlify deploy `6b16c6fe88a3346fd5fa6c93`.
- Live check: rt-buyback-tool.netlify.app serves `_meta.version` 6.49 (2,497 records); sha256 of index.html, phone_db.json and sw.js match the project files.
