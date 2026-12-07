# v6.48 resale + new-launch refresh - 7 December 2026

Stage 2 of `_refresh_template/`, run by hand on Shane's go-ahead ("Yes, run stage 2") straight after the v6.47 weekly new-price release (`_weekly_refresh/2026-12-07-v6.47-weekly`). New prices are v6.47's, carried unchanged.

## Result
- **Live**: https://rt-buyback-tool.netlify.app serves `_meta.version` 6.48. Netlify deploy `6b16980f16c4c6d6df2558b6`, state `ready`, production.
- sha256 of live index.html, phone_db.json and sw.js match the deployed copies. Inline DB equals phone_db.json. All 12 suites pass on the candidate and again on the installed project files.

## New launches added (6)
First sale after the last launch add (Infinix GT 50 Pro, 30 Oct) and on or before today. Each has an exact in-stock new Flipkart listing fetched today plus two hashed India launch/first-sale sources; tier follows the series in the DB (Edge Neo = A, Vivo X/X Pro = A, HMD = C). No resale; `price_reference_pending` set.

| Model | First sale | Launch list price | Flipkart today | Tier | Age quote at 0 months |
|---|---|---:|---:|---|---:|
| Motorola Edge 70 Neo 8/128GB | 2026-12-01 | 40,999 | 38,198 | A | 32,400 |
| Vivo X500 12/256GB | 2026-12-03 | 119,999 | 120,298 | A | 102,200 |
| Vivo X500 Pro 12/256GB | 2026-12-03 | 149,999 | 150,298 | A | 127,700 |
| Vivo X500 Pro Max 12/256GB | 2026-12-03 | 164,999 | 165,298 | A | 140,500 |
| Vivo X500 Pro Max 12/512GB | 2026-12-03 | 179,999 | 180,298 | A | 153,200 |
| HMD Rise 4G 4/64GB | 2026-12-02 | 10,999 | 11,128 | C | 9,400 |

How they were found: a 5-agent research sweep (4 brand groups + 1 launch-calendar pass), then a refute pass (one independent checker per family, brand-official + press + retailer sources) and a 2-agent gap sweep over brands the first pass could not fully cover. Corrections from the refute pass: **HMD Rise 4G list price is Rs10,999** (Rs9,999 was the Day-1 after-offer price). Motorola Edge 70 Neo list price Rs40,999; Flipkart sells it at Rs37,999 + fee during a 10-day flat discount. Vivo X500 Pro Max 12/512 is a real India variant (12GB is the only RAM tier); the Rs2,29,999 Photographer Kit is a bundle, not a variant.

`test_market_refresh.cjs` gained an additions block for the six keys (as v6.30 and v6.36 did).

## Not added
- Karbonn Rebel / Rebel Pro (6/128, 4G, first sale 4 Nov): Amazon-only, which scripted checks may not use; brand new to the catalogue. Same hold as 14 Nov.
- Lava Smart 4 Pro (4/64, 4G, ~20 Nov, Rs10,999): offline retail only, so no exact online listing can verify it.
- Not on sale in India by today: Motorola Signature 27 (launch 9 Dec), Lava Bold N4 5G / Bold N4 Pro 4G (9 Dec, Amazon), itel A300+ (announced 7 Dec, no sale date), iQOO 16 / 16s (mid-Dec), vivo V80 FE (late Dec), Xiaomi 18 Pro (2027), Lava Shark 3 5G, Karbonn Rebel 5G, Wobble Speed 5G.
- **Gaps found before the window (for the next gap audit, not added here):** Tecno Spark 50s 5G (6/128 Rs19,999, 8/128 Rs22,999) actually first went on sale **20 Oct** (offline/Amazon), not 21 Nov as noted on 14 Nov. Still open from 14 Nov: Galaxy F70 5G 4/128 + 6/128, Galaxy A08 4G 4/64 (+ M08/F08), Oppo K14 Plus.

## Resale
- Cashify still answers 403 to every exact variant page: 0 of 114 exact Superb variants verified (14 Nov: 0 of 96). Not worked around.
- Fresh estimates: 9 (7 from each family page's own selected product, 2 special sources: GudFast X60 Pro+ Rs35,900, Mobirapid S25 256 Rs53,100). Estimate = Superb ask x 0.90 (0.85 C/D/foldable); labelled `local_resale_estimate`, never a sold price.
- Blocked rows keeping their prior (expired, unused) ref: 64. No in-stock exact grade, prior ref moved to last_known: 0 (). Neither changes a quote.

| Fresh resale | Before | Before seen | After |
|---|---:|---|---:|
| iPhone 11 64GB | 16,400 | 2026-11-14 | 16,300 |
| Samsung Galaxy S25 256GB | 53,100 | 2026-11-14 | 53,100 |
| Samsung Galaxy S25+ 256GB | none | - | 55,400 |
| OnePlus Nord 5 8/256GB | none | - | 31,400 |
| Samsung Galaxy S21 FE 256GB | 21,800 | 2026-11-14 | 21,800 |
| Samsung Galaxy S23+ 512GB | none | - | 35,800 |
| Oppo F31 Pro 5G 8/128GB | none | - | 23,900 |
| Oppo Reno 15 Pro 5G 12/256GB | 50,300 | 2026-11-14 | 53,000 |
| Vivo X60 Pro+ 12/256GB | 35,900 | 2026-11-14 | 35,900 |

Resolver pinned one rise to the 8% cap: OnePlus Nord 5 8/256GB.

## Quote changes
- No-age (quick estimate) changes: 4 (gate: <= 40, no rise above 8%).
  - iPhone 11 64GB: 12,600 -> 12,500 (resale estimate 16,300)
  - Oppo Reno 15 Pro 5G 12/256GB: 45,700 -> 48,200 (resale estimate 53,000)
  - Samsung Galaxy S23+ 512GB: 33,000 -> 30,300 (resale estimate 35,800)
  - Samsung Galaxy S25+ 256GB: 46,200 -> 46,100 (resale estimate 55,400)
- The one rise (Oppo Reno 15 Pro 12/256, +5.5%) was checked by hand against its snapshot: Cashify selected product 171764, 12 GB / 256 GB, Superb, in stock at Rs58,999; content sha256 matches the stored hash.
- Age-quote changes at launch age: 9 - the 6 launches (new quotes) plus Galaxy S23+ 512 33,000 -> 30,300, Reno 15 Pro 45,700 -> 48,200, iPhone 11 64 12,600 -> 12,500.

## Tests
12 JS suites, 0 failed (candidate and installed). Resolver: 90 capped, 1 pinned, 0 inversions, no manual review. `RELEASE CHECK OK` (21 checks incl. 6 launch sanity checks).
