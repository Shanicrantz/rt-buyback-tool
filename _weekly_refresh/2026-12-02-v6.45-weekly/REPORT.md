# v6.45 weekly new-price refresh - 2 December 2026

Automated scheduled run. Template: `_refresh_template/`.

## Result
- **Live**: https://rt-buyback-tool.netlify.app serves `_meta.version` 6.45. Netlify deploy `6b101c9060d5c10a07260363`, state `ready`, production.
- sha256 of live index.html, phone_db.json and sw.js match the deployed copies. Inline DB equals phone_db.json.

## Reliance Digital still blocked (as on 29 November)
- 0 sitemap URLs, 0 Reliance prices; saved-listing recheck verified 309 of 571. Not worked around.
- **224 of the 575 valid prices are Reliance prices last seen 26 November**, carried with that original date (`carried-blocked-source.json`). **They expire on 3 December.** After that, age quotes for those models use the saved-resale fallback, which can be higher, unless a newer price is obtained.

## Counts
- Scope 2,469: 575 with a valid new price (351 read today + 224 carried), 1,894 pending.
- New prices changed: 114 (66 up, 48 down).
- Back in stock / gained a price: 26. Out of stock / lost it: 22.
- No-age quote changes: 0. Age-quote changes at launch age: 46 (26 up, 20 down).
- Identity holds: 7. Markup review: 17, kept.

## Top 10 new-price moves (by %)
| Model | Before | After | Move |
|---|---:|---:|---:|
| Lenovo Tab M11 8GB/128GB | 15,155 | 31,206 | +105.9% |
| Samsung Galaxy A36 5G 8/128GB | 28,128 | 39,698 | +41.1% |
| Samsung Galaxy A36 5G 8/256GB | 32,198 | 44,298 | +37.6% |
| Samsung Galaxy F70 Pro 5G 8/128GB | 32,198 | 42,298 | +31.4% |
| Samsung Galaxy F70 Pro 5G 8/256GB | 37,198 | 47,298 | +27.2% |
| OnePlus Pad 2 8/128GB | 37,205 | 43,998 | +18.3% |
| Samsung Galaxy S24 Ultra 256GB | 120,298 | 100,298 | -16.6% |
| Tecno Spark 50 5G 4/128GB | 17,619 | 20,128 | +14.2% |
| Samsung Galaxy F70e 5G 4GB/128GB | 18,128 | 20,628 | +13.8% |
| Redmi 14C 5G 6/128GB | 15,591 | 17,446 | +11.9% |

Galaxy A36 (both) and Lenovo Tab M11: the saved Flipkart listings themselves rechecked as the exact variant at much higher prices (Tab M11 doubled, 15,155 -> 31,206; may be a third-party seller). Passed the gate, kept.

## Largest age-quote changes (model's age since launch)
| Model | Age (months) | Before | After |
|---|---:|---:|---:|
| OnePlus 8 Pro 128GB | 80 | 15,200 | 3,500 |
| iPhone 12 Pro 128GB | 74 | 15,600 | 26,200 |
| Samsung Galaxy S23 128GB | 46 | 16,400 | 26,100 |
| OnePlus 9 128GB | 69 | 4,800 | 14,500 |
| Samsung Galaxy S24 Ultra 256GB | 35 | 46,900 | 39,100 |
| OnePlus 7 Pro 128GB | 91 | 10,800 | 3,000 |
| OnePlus 8T 128GB | 74 | 12,600 | 4,800 |
| Redmi K20 64GB | 89 | 2,100 | 6,100 |
| OnePlus 11 16/256GB | 46 | 21,000 | 17,400 |
| Lenovo Tab M11 8GB/128GB | 33 | 6,200 | 9,600 |
| Redmi Note 8 Pro 64GB | 86 | 1,900 | 4,800 |
| OnePlus 10 Pro 256GB | 56 | 11,100 | 13,800 |
| Samsung Galaxy A36 5G 8/128GB | 21 | 15,100 | 17,700 |
| Samsung Galaxy S25 256GB | 23 | 33,500 | 36,000 |
| Samsung Galaxy S25+ 256GB | 23 | 37,800 | 35,300 |

Big rises on old models (iPhone 12 Pro, S23, OnePlus 9) happen because their listing went out of stock, so the quote falls back to saved resale (designed behaviour). Big drops are the reverse.

## Markup review (kept, report only)
iPhone 16 Plus 128GB (₹79,900) · iPhone 16 Pro Max 256GB (₹135,199) · Samsung Galaxy S24 Ultra 256GB (₹100,298) · Samsung Galaxy A55 5G 8/128GB (₹43,189) · Samsung Galaxy M35 5G 8/128GB (₹30,128) · Oppo Find X8 Pro 16/512GB (₹110,298) · Redmi Note 14 Pro 5G 8/128GB (₹27,516) · Redmi Note 14 Pro 5G 8/256GB (₹29,127) · iPhone 16 Plus 256GB (₹90,199) · Samsung Galaxy S23 Ultra 512GB (₹162,298) · OnePlus 10 Pro 128GB (₹45,651) · Samsung Galaxy F14 5G 4/128GB (₹17,619) · Samsung Galaxy F14 5G 6/128GB (₹18,619) · iPad mini 7 (A17 Pro) 128GB WiFi (₹66,400) · CMF Buds Pro 2 (₹4,299) · Redmi Buds 6 (₹2,999) · Poco C75 5G 4/64GB (₹10,999)

## Gained a price
Samsung Galaxy S26 256GB, Samsung Galaxy A55 5G 8/128GB, Oppo Reno 11 8/128GB, Samsung Galaxy A34 5G 8/128GB, Oppo Reno 11 8/256GB, OnePlus Nord 5 8/256GB, OnePlus Nord CE 5 8/256GB, OnePlus 7 Pro 128GB, OnePlus 8 Pro 128GB, OnePlus 8T 128GB, Redmi 8 64GB, Redmi Note 11T 5G 64GB, Oppo F27 Pro+ 5G 8/128GB, Realme C65 5G 6/128GB, Moto G35 5G 8/128GB, Oppo F31 Pro+ 5G 12/256GB, Samsung Galaxy M56 5G 8/128GB, Samsung Galaxy F14 5G 4/128GB, Lava Yuva 2 Pro (4GB/64GB), iQOO 15 16/512GB, Oppo Reno 15C 5G 12/256GB, Realme Narzo 100x 5G (6GB/256GB), Motorola G Max 5G 6/128GB, Oppo Reno 13 8/128GB, Lava Bold N4 Pro 5G 6/128GB, OnePlus 11 16/256GB

## Lost a price
iPhone 12 Pro 128GB, Samsung Galaxy S23 128GB, Samsung Galaxy Z Fold 6 256GB, Samsung Galaxy A26 5G 8/128GB, OnePlus Nord 3 8/128GB, OnePlus Nord CE 4 8/128GB, Redmi Note 8 Pro 64GB, Redmi K20 64GB, OnePlus 9 128GB, OnePlus 10 Pro 256GB, Motorola Edge 30 Fusion 128GB, Realme 13+ 5G 8/256GB, Samsung Galaxy A17 5G 8/256GB, Redmi 13C 5G (6GB/128GB), Tecno Pova 7 5G (8GB/128GB), Tecno Pova 7 5G (8GB/256GB), Tecno Spark 10 (8GB/128GB), Lava Bold N1 5G (4GB/128GB), Samsung Galaxy M04 4GB/64GB, Realme 15 5G (8GB/128GB), Redmi 15 5G (8GB/128GB), Lava Play Max 5G 6/128GB

## Tests
12 JS suites, 0 failed. Resolver: 89 capped, 0 inversions, no manual review. `RELEASE CHECK OK` (13 checks).

## Identity holds
redmi_11_prime_128, realme_c65_6_128, samsung_a06_4_128, samsung_a06_6_128, samsung_a06_5g_4_64, lava_virat_v1_5g_4_64, lava_bold_n2_5g_4_64
