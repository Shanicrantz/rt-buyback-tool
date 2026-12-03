# v6.46 weekly new-price refresh - 3 December 2026

Automated scheduled run. Template: `_refresh_template/`.

## Result
- **Live**: https://rt-buyback-tool.netlify.app serves `_meta.version` 6.46. Netlify deploy `6b112c1a1ab390f2d36ba84a`, state `ready`, production.
- sha256 of live index.html, phone_db.json and sw.js match the deployed copies. Inline DB equals phone_db.json.

## Reliance Digital still blocked (third run: 29 Nov, 2 Dec, 3 Dec)
- 0 sitemap URLs, 0 Reliance prices; 224 saved Reliance listings answered HTTP 403. Not worked around.
- Those 224 prices were last seen 26 November, passed the 7-day limit today and were not carried (0 carried). 91 of these models now have no new price; the other 133 use a Flipkart listing, often higher.
- All 491 valid prices come from Flipkart and were read today.

## Counts
- Scope 2,469: 491 with a valid new price, 1,978 pending (2 December: 575, including 224 carried).
- New prices changed: 192 (153 up, 39 down). Many are a switch from the expired Reliance price to Flipkart, not a market move.
- Gained a price: 22. Lost it: 106 (91 expired Reliance, 15 no longer verified on their own listing).
- No-age quote changes: 0. Age-quote changes at launch age: 51 (19 up, 32 down). The "before" side already treats the expired Reliance prices as expired. 9 of the rises are new launches whose quote returned after expiry.
- **No saved-price age quote: iPhone Duo 256GB / 512GB / 1TB / 2TB** (no valid new price, no resale). Enter today's price at the counter.
- Identity holds: 7 cross-network rejections, plus 20 RAM holds. Markup review: 16, kept.

## Top 10 new-price moves (by %)
| Model | Before | After | Move |
|---|---:|---:|---:|
| Oppo A6x 5G 4/64GB | 19,999 | 35,198 | +76.0% |
| Redmi Buds 6 | 2,999 | 5,038 | +68.0% |
| Oppo A6x 5G 4/128GB | 23,999 | 39,198 | +63.3% |
| Realme P4 5G (8GB/128GB) | 19,499 | 31,198 | +60.0% |
| Lenovo Tab M11 8GB/128GB | 31,206 | 15,904 | -49.0% |
| Realme P4 Lite 5G (6GB/128GB) | 15,999 | 23,128 | +44.6% |
| Realme P4 5G (8GB/256GB) | 21,499 | 30,128 | +40.1% |
| Samsung Galaxy S23 FE 128GB | 80,298 | 50,289 | -37.4% |
| Poco M7 Plus 5G 6/128GB | 16,999 | 23,119 | +36.0% |
| Samsung Galaxy F56 5G 8/128GB | 24,999 | 33,698 | +34.8% |

Odd: Lenovo Tab M11 went 15,155 -> 31,206 -> 15,904 over three runs (listing price swings). Oppo A6x 4/64 (+76%) was not a Reliance switch. Passed the gate, kept.

## Largest age-quote changes (model's age since launch)
| Model | Age (months) | Before | After |
|---|---:|---:|---:|
| Oppo Find X10 Pro Max 12/512GB | 2 | none | 163,500 |
| Vivo X Fold6 12/512GB | 2 | none | 158,300 |
| Oppo Find X10 12/512GB | 2 | none | 139,000 |
| Oppo Find X10 12/256GB | 2 | none | 114,500 |
| Vivo V80 8/512GB | 2 | none | 65,500 |
| Vivo V80 8/256GB | 2 | none | 57,400 |
| Vivo V80 8/128GB | 2 | none | 51,600 |
| Vivo S2 FE 8/128GB | 2 | none | 35,300 |
| Vivo S2 FE 6/128GB | 2 | none | 32,000 |
| iPhone 17 Pro Max 2TB | 15 | 161,400 | 139,100 |
| iPhone 16 Plus 128GB | 27 | 52,400 | 37,600 |
| iPhone 15 128GB | 39 | 37,700 | 24,900 |
| OnePlus 8 Pro 128GB | 80 | 3,500 | 15,200 |
| iPhone 17 Pro Max 256GB | 15 | 99,100 | 89,900 |
| iPhone 17 Pro 256GB | 15 | 89,100 | 80,600 |
| OnePlus 7 Pro 128GB | 91 | 3,000 | 10,800 |
| iPhone 15 Pro 128GB | 39 | 55,200 | 47,900 |
| iPhone 17 512GB | 15 | 76,800 | 70,300 |
| Samsung Galaxy Tab S9 WiFi 8/128GB | 40 | 31,600 | 25,400 |
| OnePlus 12 12/256GB | 35 | 28,300 | 23,500 |

## Markup review (kept, report only)
iPhone 15 128GB (₹70,298) · iPhone 16 Plus 128GB (₹80,199) · iPhone 16 Pro Max 256GB (₹135,199) · Samsung Galaxy S24 Ultra 256GB (₹100,298) · Samsung Galaxy M35 5G 8/128GB (₹30,128) · Oppo Find X8 Pro 16/512GB (₹110,298) · Redmi Note 14 Pro 5G 8/128GB (₹27,516) · Redmi Note 14 Pro 5G 8/256GB (₹29,126) · Samsung Galaxy S24 Ultra 512GB (₹145,298) · iPhone 16 Plus 256GB (₹90,199) · Samsung Galaxy S23 Ultra 512GB (₹162,298) · OnePlus 10 Pro 128GB (₹45,651) · Samsung Galaxy F14 5G 4/128GB (₹17,619) · Samsung Galaxy F14 5G 6/128GB (₹18,619) · Redmi Buds 6 (₹5,038) · Poco C75 5G 4/64GB (₹11,128)

## Gained a price
iPhone 15 Pro 128GB, Samsung Galaxy Z Fold 6 256GB, OnePlus 12 12/256GB, Vivo X300 12/256GB, Motorola Razr 50 8/256GB, Realme 13 Pro+ 5G 8/256GB, Samsung Galaxy S24 Ultra 512GB, Realme 13 Pro 5G 8/256GB, iQOO Neo 6 128GB, Motorola Edge 30 Fusion 128GB, Oppo F27 Pro+ 5G 8/256GB, iQOO Z9s 5G 8/256GB, Realme 15 Pro 5G 8/256GB, Tecno Pova 7 5G (8GB/256GB), Tecno Spark 10 (8GB/128GB), iQOO Neo 10 5G 12/256GB, Realme 12 5G (8GB/128GB), Realme 12+ 5G (8GB/256GB), Realme 15T 5G (8GB/128GB), Vivo T5 5G (6GB/128GB), Redmi 15 5G (8GB/128GB), Lava Play Max 5G 6/128GB

## Lost a price
iPhone 13 128GB, iPhone 14 128GB, iPhone 16 128GB, iPhone 16e 128GB, iPhone Air 256GB, Samsung Galaxy S26 256GB, Samsung Galaxy S26+ 256GB, Samsung Galaxy A55 5G 8/128GB, OnePlus 13 12/256GB, OnePlus 15 12/256GB, Vivo Y31 Pro 5G 8/128GB, Oppo Find X9 Pro 16/512GB, Oppo Reno 11 8/128GB, Realme GT 7 5G 8/256GB, Samsung Galaxy A57 5G 8/256GB, Samsung Galaxy S26+ 512GB, Vivo V60e 8/256GB, Oppo Reno 11 8/256GB, Vivo V60 8/256GB, OnePlus Nord 5 8/256GB, Vivo Y400 5G 8/256GB, iPhone Air 512GB, Samsung Galaxy S26 Ultra 1TB, OnePlus Nord CE 5 8/256GB, Samsung Galaxy S25 512GB, OnePlus 7 Pro 128GB, OnePlus 8 Pro 128GB, Redmi 8 64GB, Redmi 10 Prime 128GB, Poco C75 5G 4/128GB, Oppo Reno 13 Pro 5G 12/512GB, Oppo A6 Pro 5G 8/128GB, Oppo A6 Pro 5G 8/256GB, Samsung Galaxy A06 5G 4/64GB, Google Pixel 10 Pro 16/256GB, iPhone Air 1TB, Vivo V60 12/256GB, Vivo V60 16/512GB, Realme 15 Pro 5G 8/128GB, Samsung Galaxy M56 5G 8/128GB, Samsung Galaxy F56 5G 8/256GB, iPad mini 7 (A17 Pro) 128GB WiFi, iPad Air M3 11" 128GB WiFi, iPad Air M3 13" 128GB WiFi, Samsung Galaxy Tab S9 FE WiFi 128GB, Samsung Galaxy Buds 3, OnePlus Pad 2 12/256GB, Xiaomi Pad 7 8/128GB, OnePlus Buds 3, CMF Buds Pro 2, Oppo K14x 5G 4/128GB, Oppo K14x 5G 6/128GB, Oppo K14 5G 8/256GB, Oppo A6x 5G 6/128GB, Oppo A6 5G 4/128GB, Oppo A6 5G 6/128GB, Oppo A6 5G 6/256GB, Redmi Note 15 Pro 5G (8GB/256GB), Samsung Galaxy A57 5G 12/256GB, Itel Zeno 100 (4GB/64GB), iPad 11th gen (A16) 256GB WiFi, iPad Air M4 11" 128GB WiFi, iPad Air M4 13" 128GB WiFi, iPad Pro M5 13" 256GB WiFi, Lenovo Idea Tab Pro 8/128GB WiFi, OnePlus Pad 3 12/256GB, OnePlus Pad 4 12GB/512GB, Redmi Pad 2 4GB/128GB, Vivo V70 8GB/256GB, Vivo V70 Elite 12GB/512GB, Vivo Y19s 5G (4GB/64GB), Vivo Y19s 5G (4GB/128GB), Vivo Y21 5G (8GB/128GB), Realme GT 7 5G (12GB/256GB), Realme GT 7T 5G (12GB/512GB), Realme P4 5G (6GB/128GB), Oppo Reno 15 Pro Mini 5G 12/256GB, Oppo Reno 16C 5G 8/128GB, Realme 16 Pro 5G (8GB/128GB), Realme 16 Pro 5G (12GB/256GB), Vivo T5 Lite 5G 4/128GB, Vivo T5 Lite 5G 6/128GB, Vivo T5 Lite 5G 6/256GB, Vivo Y400 Pro 5G 8/128GB, Vivo Y400 Pro 5G 8/256GB, Samsung Galaxy Z Flip8 12GB/256GB, iQOO Z11 5G 12/256GB, Oppo Find X9 16/512GB, Vivo Y31t 5G 6/256GB, Realme 16 Pro 5G Harry Potter Edition 12/256GB, OnePlus 15 16/512GB, OnePlus 13 16/512GB, OnePlus 13R 12/256GB, OnePlus 13R 16/512GB, Oppo K13 Turbo 5G 8/128GB, Oppo K13 Turbo 5G 8/256GB, Oppo K13 Turbo Pro 5G 12/256GB, Oppo K13 Turbo Pro 5G 8/256GB, Poco M7 Plus 5G 8/128GB, Realme 15x 5G (8GB/256GB), Vivo Y19e 4/64GB, Vivo Y31 5G 6/128GB, iPhone Duo 256GB, iPhone Duo 512GB, iPhone Duo 1TB, iPhone Duo 2TB

## Tests
12 JS suites, 0 failed. Resolver: 89 capped, 0 inversions, no manual review. `RELEASE CHECK OK` (13 checks).

## RAM identity holds
oneplus_6t_128, oneplus_7_pro_256, redmi_9_power_128, xiaomi_mi_11_lite_ne_128, redmi_note_10s_128, redmi_note_10_lite_128, poco_x3_pro_128, poco_m3_64, oneplus_10t_256, oneplus_nord_ce_2_128, redmi_note_11_64, redmi_note_11s_128, redmi_note_11_pro_128, redmi_note_11_pro_plus_128, redmi_note_11t_5g_128, poco_m4_pro_5g_64, poco_m4_pro_5g_128, moto_edge_30_128, moto_g82_128, moto_g62_5g_128
