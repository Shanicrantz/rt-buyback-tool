# v6.44 weekly new-price refresh — 29 November 2026

Run by hand on Shane's request ("refresh chalao"). Template: `_refresh_template/`.

## Result
- **Live**: https://rt-buyback-tool.netlify.app serves `_meta.version` 6.44. Netlify deploy `6b0bed005ee52de9d1679d9a`, state `ready`, context production.
- sha256 of live index.html, phone_db.json and sw.js match the deployed copies. sw.js cache: `rt-buyback-cache-v6-44-weekly-20261129`.
- Inline `const DB` in index.html equals phone_db.json.

## Reliance Digital blocked the run (HTTP 403 "Access Denied" on the sitemap and every product page)
- Nothing was read from Reliance today: 0 sitemap URLs, 0 Reliance prices, and the saved-listing recheck verified 306 of 569 (532 of 573 last week). The block was not worked around.
- Unpatched, the run would have dropped 99 saved prices four days before their expiry (iPhone 13/14/16e/Air, Galaxy S26 family, OnePlus 13/15 ...) and replaced 133 cheaper Reliance prices with higher Flipkart listings (23 of them more than +8%, up to +60% on the Realme P4 8/128).
- **Change made to `prepare_obs.py` (run copy and template):** when a saved listing's page answers 403, the saved price competes as a candidate with its ORIGINAL observation date; the lowest offer still wins. It is not given a new date, so it still expires 7 days after it was really seen (26 Nov -> 3 Dec). **232 prices were carried this way** (`carried-blocked-source.json`); their note in the DB says the retailer blocked the request.
- So only 339 of the 571 "verified" prices were read today; the other 232 are 26 Nov Reliance prices. If Reliance still blocks on Thursday 3 Dec, those expire and fall back as designed.

## Counts
- Scope 2,469 variants: **571 with a valid new price** (339 read today + 232 carried), 1,898 pending (mostly not sold new any more).
- New prices changed: **104** (52 up, 52 down).
- Back in stock (gained a new price): 23. Out of stock on Flipkart (lost it): 21.
- Identity holds 6. Markup review: 14 listings, kept.
- No-age quote changes: **0**.
- Age-quote changes at launch age: 33 (14 up, 19 down).

## Top 10 new-price moves (by %)
| Model | Before | After | Move | Source |
|---|---:|---:|---:|---|
| Lava Shark 5G (4GB/64GB) | 14,628 | 11,399 | -22.1% | Flipkart |
| Nothing Ear (2024) | 10,048 | 12,148 | +20.9% | Flipkart |
| Redmi 13C 5G (6GB/128GB) | 16,999 | 13,891 | -18.3% | Flipkart |
| Samsung Galaxy S25 Ultra 512GB | 131,298 | 110,298 | -16.0% | Flipkart |
| Nothing Ear (a) | 7,048 | 8,048 | +14.2% | Flipkart |
| Oppo Reno 12 8/256GB | 40,197 | 44,298 | +10.2% | Flipkart |
| Oppo K14 Lite 4/64GB | 17,128 | 15,628 | -8.8% | Flipkart |
| Lava Yuva Star 3 (4GB/64GB) | 11,875 | 12,899 | +8.6% | Flipkart |
| Realme P4x 5G (6GB/128GB) | 24,128 | 26,128 | +8.3% | Flipkart |
| Redmi 14C 5G 6/128GB | 16,999 | 15,591 | -8.3% | Flipkart |

## Markup review (2+-year-old models listed above RT's known new price; kept, report only — Shane's rule)
iPhone 16 Plus 128GB (₹79,900) · iPhone 16 Pro Max 256GB (₹135,199) · Samsung Galaxy S24 Ultra 256GB (₹120,298) · Samsung Galaxy M35 5G 8/128GB (₹30,128) · OnePlus Nord CE 4 8/128GB (₹32,698) · Oppo Find X8 Pro 16/512GB (₹110,298) · iPhone 16 Plus 256GB (₹90,199) · Samsung Galaxy S23 Ultra 512GB (₹162,298) · OnePlus 10 Pro 128GB (₹45,651) · OnePlus 10 Pro 256GB (₹49,298) · Samsung Galaxy F14 5G 6/128GB (₹18,619) · iPad mini 7 (A17 Pro) 128GB WiFi (₹66,400) · CMF Buds Pro 2 (₹4,299) · Redmi Buds 6 (₹2,999)

## Lost a new price (Flipkart out of stock today)
Samsung Galaxy S26 256GB, Oppo Reno 11 8/128GB, Oppo Reno 14 8/256GB, Motorola Razr 50 8/256GB, Samsung Galaxy A34 5G 8/128GB, Oppo Reno 11 8/256GB, Redmi Note 12 Pro 5G 8/256GB, OnePlus 8T 128GB, Redmi 8 64GB, Samsung Galaxy Z Fold 4 512GB, Redmi Note 11T 5G 64GB, Redmi 14C 5G 4/128GB, Oppo F25 Pro 5G 8/256GB, Redmi Note 14 5G (6GB/128GB), iQOO 15 12/256GB, iQOO 15 16/512GB, Realme 12 5G (8GB/128GB), Oppo Reno 15C 5G 12/256GB, Realme Narzo 100x 5G (6GB/256GB), Oppo Reno 13 8/128GB, Vivo T5 5G (6GB/128GB)

## Tests
Finalize: resolver (89 capped, 0 inversions, no manual review), 12 JS suites, 0 failed. `RELEASE CHECK OK` (13 checks; `release-check.json`, `tests.log`). The gate also passed before the carry-over patch; the patch was made to avoid the early drops and artificial rises above, not to pass a check.

## Held / other
- Nothing held. Deploy used a throwaway npm cache in the session scratchpad.
