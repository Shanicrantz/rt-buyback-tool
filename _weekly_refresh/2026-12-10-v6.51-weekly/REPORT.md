# v6.51 weekly new-price refresh (2026-12-10)

**Live:** yes. Netlify deploy `6b1a6668ad2653ad98018831`, state ready; live index.html, phone_db.json and sw.js sha256 match the build. Cache `rt-buyback-cache-v6-51-weekly-20261210`.

## Counts
- Scope 2486 variants; verified 491, pending 1995 (Flipkart 469 verified; Reliance 0, still blocked; no carried-blocked rows).
- New prices changed: 125 (47 up, 78 down).
- Back in stock: 16. Out of stock: 28.
- No-age quote changes: 1 (Oppo K14 Lite 4/64GB: Rs10,800 → Rs10,500; new cash 15,128 → 14,628).
- Actual-age (launch) quote changes: 38 (12 up, 26 down).
- Resolver: 90 capped, 0 pinned, 0 numeric inversions, 0 manual review. Identity holds 7.
- Tests: 12 JS suites, 0 failed. RELEASE CHECK OK.

## Top 10 new-price moves
| Model | Before | After | % |
|---|---|---|---|
| Oppo A6x 5G 4/128GB | 24,007 | 39,198 | +63.3 |
| Oppo F33 5G 6/128GB | 28,128 | 35,198 | +25.1 |
| Oppo F33 Pro 5G 8/128GB | 32,198 | 40,198 | +24.8 |
| Realme GT 7T 5G 12/256GB | 43,298 | 33,698 | −22.2 |
| Oppo Reno 12 Pro 5G 12/256GB | 45,298 | 54,298 | +19.9 |
| OnePlus Buds Pro 3 | 11,148 | 13,148 | +17.9 |
| Samsung Galaxy S24 Ultra 256GB | 120,298 | 100,298 | −16.6 |
| Redmi Note 15 5G 8/128GB | 28,128 | 32,173 | +14.4 |
| Samsung Galaxy S23 FE 128GB | 70,298 | 60,298 | −14.2 |
| Oppo F33 5G 8/256GB | 32,198 | 36,681 | +13.9 |

## Odd / worth a look
- Oppo A6x 5G 4/128GB +63% (24,007 → 39,198) looks like a wrong or third-party listing for a budget phone. Release check passed and it did not change a no-age quote; age quotes are bounded by the engine. Not edited (scripts are not edited to pass checks).
- Oppo F33 / F33 Pro rises of ~25% likewise worth a manual glance.

## Old-model markup review (kept, reported only — Shane's rule), 18 models
iPhone 15 128GB (68,298, 1.16x RT new); iPhone 16 Plus 128GB (80,199, 1.22x); iPhone 16 Plus 256GB (90,199, 1.19x); iPhone 16 Pro Max 256GB (135,199, 1.35x); Samsung S24 Ultra 256GB (100,298, 1.39x); Samsung S23 Ultra 512GB (133,398, 1.42x); Samsung M35 5G 8/128 (30,128, 1.77x); Samsung F14 5G 4/128 (17,619, 1.31x); Samsung F14 5G 6/128 (18,619, 1.24x); Oppo Find X8 Pro 16/512 (110,298, 1.10x); Redmi Note 14 5G 8/128 (26,629, 1.48x); Redmi Note 14 5G 8/256 (28,129, 1.41x); Redmi Note 14 Pro 5G 8/128 (27,481, 1.19x); Redmi Note 14 Pro 5G 8/256 (29,115, 1.12x); OnePlus 10 Pro 128GB (45,177, 1.26x); Lava Blaze 2 5G 6/128 (13,999, 1.17x); Redmi Buds 6 (5,038, 2.02x; age quote 2,368 = 2.15x saved resale 1,100); Poco C75 5G 4/64 (11,128, 1.39x).

## Held
Nothing held beyond the resolver's standard identity holds (7).
