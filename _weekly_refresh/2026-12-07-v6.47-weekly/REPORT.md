# v6.47 weekly new-price refresh - 7 December 2026

Hand run on Shane's request ("run refresh"). Template: `_refresh_template/`.

## Result
- **Live**: https://rt-buyback-tool.netlify.app serves `_meta.version` 6.47. Netlify deploy `6b168f03e2252379e2d63926`, state `ready`, production.
- sha256 of live index.html, phone_db.json and sw.js match the deployed copies. Inline DB equals phone_db.json.

## Reliance Digital still blocked (fourth run: 29 Nov, 2 Dec, 3 Dec, 7 Dec)
- 0 sitemap URLs, 0 Reliance prices. Not worked around. All valid prices come from Flipkart, read today.
- Flipkart verified 460; saved-listing recheck verified 447 of 491. Coverage is now Flipkart-only; a replacement source is Shane's call.

## Counts
- Scope 2,469: 486 with a valid new price, 1983 pending (3 December: 491).
- New prices changed: 145 (41 up, 104 down).
- Gained a price: 29. Lost it: 34.
- No-age quote changes: 0.
- Age-quote changes at launch age: 59 (29 up, 30 down).
- **iPhone Duo (all 4) has a saved-price quote again**: Flipkart lists 256GB/512GB/1TB/2TB at Rs3,00,199 / 3,25,199 / 3,75,199 / 4,50,199 (incl. Rs299 fee); quotes at 2 months 2,15,700 / 2,33,700 / 2,69,600 / 3,23,500.
- Identity holds: 6 cross-network rejections, plus 20 RAM holds. Markup review: 18, kept.

## Evidence check of every age-quote rise (added this run)
All 17 models whose launch-age quote rose were re-checked by 7 independent agents from the saved hashed snapshots only (no refetch): exact model/RAM/storage, sold new (not renewed/open box), in stock, selling price + fee equal to the accepted amount, no exchange/bank offer needed. **17/17 OK.** Notes: iPhone Duo 256GB carries Flipkart's `nonBuyable: NO_PINCODE` flag (the collector sets no pincode; Moradabad delivery is never checked) - second checker confirmed it is listed in stock with Buy/Add to cart; Galaxy S25+ 256GB's Rs69,999 is a sale price (base finalPrice 76,499).

## Top 10 new-price moves (by %)
| Model | Before | After | Move |
|---|---:|---:|---:|
| Oppo A6x 5G 4/64GB | 35,198 | 20,029 | -43.1% |
| Samsung Galaxy S23 FE 128GB | 50,289 | 70,298 | +39.8% |
| Oppo A6x 5G 4/128GB | 39,198 | 24,007 | -38.8% |
| Samsung Galaxy A36 5G 8/128GB | 39,698 | 28,728 | -27.6% |
| Samsung Galaxy Z Fold 5 512GB | 165,298 | 120,298 | -27.2% |
| Samsung Galaxy A36 5G 8/256GB | 44,298 | 32,798 | -26.0% |
| Nothing Ear (2024) | 12,148 | 9,048 | -25.5% |
| Nothing Ear (a) | 8,048 | 6,048 | -24.9% |
| Samsung Galaxy F70 Pro 5G 8/128GB | 42,298 | 32,698 | -22.7% |
| Samsung Galaxy F70 Pro 5G 8/256GB | 47,298 | 37,698 | -20.3% |

Oppo A6x 5G 4/64 and 4/128 came back down (35,198 -> 20,029 and 39,198 -> 24,007), reversing last run's +76% / +63% listing swing. Galaxy Z Fold 5 512GB 165,298 -> 120,298.

## Largest age-quote changes (model's age since launch)
| Model | Age (months) | Before | After |
|---|---:|---:|---:|
| iPhone Duo 2TB | 2 | none | 323,500 |
| iPhone Duo 1TB | 2 | none | 269,600 |
| iPhone Duo 512GB | 2 | none | 233,700 |
| iPhone Duo 256GB | 2 | none | 215,700 |
| Samsung Galaxy Z Fold 5 512GB | 40 | 49,800 | 36,600 |
| iPhone 14 Pro Max 128GB | 51 | 46,800 | 35,100 |
| OnePlus 9 128GB | 69 | 14,500 | 4,900 |
| OnePlus 9R 128GB | 68 | 13,300 | 5,000 |
| Samsung Galaxy S24 Ultra 256GB | 35 | 39,100 | 46,900 |
| iPhone 15 Pro 128GB | 39 | 47,900 | 55,200 |
| OnePlus 12 12/256GB | 35 | 23,500 | 28,300 |
| Samsung Galaxy S23 FE 128GB | 38 | 18,200 | 22,900 |
| OnePlus 11 16/256GB | 46 | 17,400 | 21,000 |
| Redmi Note 12 Pro 5G 8/256GB | 47 | 12,400 | 9,100 |
| OnePlus 10T 128GB | 52 | 11,400 | 14,500 |
| iPhone 17 256GB | 15 | 54,900 | 57,400 |
| iPhone 17 512GB | 15 | 70,300 | 72,800 |
| Samsung Galaxy A36 5G 8/128GB | 21 | 17,700 | 15,500 |
| Samsung Galaxy S25 256GB | 23 | 36,000 | 34,200 |
| Samsung Galaxy A54 5G 8/128GB | 45 | 13,800 | 12,200 |

Odd but by design: OnePlus 9 / 9R (68-69 months) gained old-stock Flipkart listings (30,660 / 30,227), so their age quote is now new x age% (4,900 / 5,000) instead of the saved-resale fallback (14,500 / 13,300). The quote swings with listing availability (same effect as OnePlus 8 Pro last run). Lost-price models (iPhone 15 Pro 128, OnePlus 12 12/256, OnePlus 10T, OnePlus 11 16/256 ...) rose because they fell back to the saved-resale rate.

## Markup review (kept, report only)
iPhone 15 128GB (Rs68,298) · iPhone 16 Plus 128GB (Rs80,199) · iPhone 16 Pro Max 256GB (Rs135,199) · Samsung Galaxy S24 Ultra 256GB (Rs120,298) · Samsung Galaxy A55 5G 8/128GB (Rs43,189) · Samsung Galaxy M35 5G 8/128GB (Rs30,128) · Oppo Find X8 Pro 16/512GB (Rs110,298) · Redmi Note 14 5G 8/128GB (Rs26,629) · Redmi Note 14 Pro 5G 8/128GB (Rs27,505) · Oppo A3 Pro 5G 8/128GB (Rs26,128) · Redmi Note 14 Pro 5G 8/256GB (Rs30,128) · Redmi Note 14 5G 8/256GB (Rs28,129) · iPhone 16 Plus 256GB (Rs90,199) · OnePlus 10 Pro 128GB (Rs45,177) · Samsung Galaxy F14 5G 4/128GB (Rs17,619) · Samsung Galaxy F14 5G 6/128GB (Rs18,619) · Redmi Buds 6 (Rs5,038) · Poco C75 5G 4/64GB (Rs11,128)

## Gained a price
iPhone 14 Pro Max 128GB, Samsung Galaxy A55 5G 8/128GB, Samsung Galaxy A26 5G 8/128GB, OnePlus 15 12/256GB, Vivo V50 8/256GB, Redmi Note 14 5G 8/128GB, Samsung Galaxy A54 5G 8/128GB, Oppo A3 Pro 5G 8/128GB, Redmi Note 14 5G 8/256GB, Redmi Note 12 Pro 5G 8/256GB, OnePlus 9 128GB, OnePlus 9R 128GB, Redmi 9 Activ 64GB, Realme 13+ 5G 8/256GB, Oppo Reno 13 Pro 5G 12/512GB, Samsung Galaxy A17 5G 8/256GB, Samsung Galaxy Tab S9 FE WiFi 128GB, Oppo A6x 5G 6/128GB, Redmi Note 14 5G (6GB/128GB), Itel Zeno 100 (4GB/64GB), iQOO Z10 5G 12/256GB, Oppo Reno 16C 5G 8/128GB, Tecno Camon 50 Ultra 5G 8/256GB, Oppo Reno 14 12/256GB, Infinix Hot 60 5G+ 6/128GB, iPhone Duo 256GB, iPhone Duo 512GB, iPhone Duo 1TB, iPhone Duo 2TB

## Lost a price
iPhone 15 Pro 128GB, OnePlus 12 12/256GB, OnePlus Nord CE 5 8/128GB, Vivo X300 12/256GB, Vivo Y400 5G 8/128GB, Realme Narzo 80 Pro 5G 8/128GB, Motorola Razr 50 8/256GB, Realme 13 Pro+ 5G 8/256GB, Samsung Galaxy S24 Ultra 512GB, OnePlus 13s 12/512GB, Samsung Galaxy S23 Ultra 512GB, Realme 13 Pro 5G 8/256GB, OnePlus 10T 128GB, Oppo F27 Pro+ 5G 8/256GB, iQOO Z9s 5G 8/256GB, Moto G35 5G 8/128GB, Oppo F31 Pro+ 5G 12/256GB, Oppo Reno 15 Pro 5G 12/256GB, Oppo Reno 15 Pro 5G 12/512GB, Realme 15 Pro 5G 8/256GB, Samsung Galaxy Z Flip 7 FE 128GB, Oppo F25 Pro 5G 8/128GB, Oppo F33 Pro 5G 8/256GB, Tecno Spark 10 (8GB/128GB), iPad Pro M5 11" 256GB WiFi, iQOO Z9s Pro 5G 12/256GB, Realme 12 5G (8GB/128GB), Realme 12+ 5G (8GB/256GB), Realme 15T 5G (8GB/128GB), Realme 15T 5G (12GB/256GB), Oppo Reno 15C 5G 12/256GB, Vivo T5 5G (6GB/128GB), OnePlus 11 16/256GB, Lava Blaze AMOLED 2 5G 6/128GB

## Tests
12 JS suites, 0 failed. Resolver: 89 capped, 0 inversions, no manual review. `RELEASE CHECK OK` (13 checks).

## RAM identity holds
oneplus_6t_128, oneplus_7_pro_256, redmi_9_power_128, xiaomi_mi_11_lite_ne_128, redmi_note_10s_128, redmi_note_10_lite_128, poco_x3_pro_128, poco_m3_64, oneplus_10t_256, oneplus_nord_ce_2_128, redmi_note_11_64, redmi_note_11s_128, redmi_note_11_pro_128, redmi_note_11_pro_plus_128, redmi_note_11t_5g_128, poco_m4_pro_5g_64, poco_m4_pro_5g_128, moto_edge_30_128, moto_g82_128, moto_g62_5g_128
