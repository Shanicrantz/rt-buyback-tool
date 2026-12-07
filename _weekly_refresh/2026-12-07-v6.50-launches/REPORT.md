# v6.50: launch gap fix, part 2 (7 December 2026)

After v6.49 Shane asked to check the three remaining missed models: Redmi 17C 5G, itel City 300 5G and HMD Vibe 2 Pro. This release only adds launches; every other model is carried unchanged from v6.49 (0 no-age quote changes). The method is the same as v6.49 (`prepare_launches.py` and unchanged template scripts); see that folder's REPORT.md.

## Added (4)

| Model | First sale | Launch list price (Rs) | Flipkart today, incl. fee (Rs) | Tier | Quote at its age, 2 months (Rs) |
|---|---|---:|---:|---|---:|
| Redmi 17C 5G 4/128GB | 7 Oct | 20,999 | 20,817 | D | 17,000 |
| Redmi 17C 5G 6/128GB | 7 Oct | 22,999 | 22,798 | D | 18,600 |
| HMD Vibe 2 Pro 5G 6/128GB | 8 Oct | 15,999 | 17,128 | C | 13,900 |
| HMD Vibe 2 Pro 5G 8/128GB | 8 Oct | 17,999 | 19,128 | C | 15,600 |

Tiers follow the series already in the DB: the Redmi C series (15C / 14C) is D, and HMD Vibe 2 5G is C. As with every launch add, no resale reference is set, so the quote needs a device age.

Notes:
- **Redmi 17C 5G**:
  - The first sale was 7 Oct on Amazon, mi.com and Xiaomi stores. 1 Oct was the announcement.
  - Xiaomi raised the 4/128 to Rs 21,999 around 16 Nov.
  - Flipkart sells it only through third-party sellers, who show an inflated MRP (Rs 39,999 / 44,999) and have a 2.6-star rating. The snapshot checker flagged this. The selling price used (Rs 20,688 + fee) is below Xiaomi's own Rs 21,999, so it is a fair current price, and the unit is new with a 1-year manufacturer warranty.
  - The 4G "Redmi 17C" is a China-only phone and was not added.
- **HMD Vibe 2 Pro 5G** (HMD writes "Vibe2 Pro 5G"):
  - Rs 14,999 / Rs 16,999 was HMD's "special launch price". The list price is Rs 15,999 / Rs 17,999 (four outlets), the same rule as the HMD Rise in v6.48.
  - The first sale was 8 Oct, Flipkart Big Billion Days early access (open to everyone 9 Oct).
  - Flipkart sells it today at Rs 16,999 / Rs 18,999.

## Not added (1, held)

- **itel City 300 5G 4/64 (Rs 14,999, first sale 14 Oct)**: sold in shops only. Its single Flipkart listing (third-party, Blue 64GB) is OUT_OF_STOCK today, so no current new price can be verified. A 6/128 appears only in itel's spec table and has no India price or listing. It is in `launch-held.json`.

## Checks

- **Research:** one finder and one independent skeptic per family. All three were confirmed; no corrections.
- **Probe:** `probe_launches.py`. All 16 receipts are HTTP 200 with sha256 matching the saved body.
- **Snapshot re-check:** independent agents read only the saved Flipkart snapshots, and all four listings pass: exact model (Vibe2 Pro, not the base Vibe2), selected RAM and storage, new, IN_STOCK, price plus the Rs 129 Protect Promise fee, and no bank or exchange offer needed. The Redmi 6/128 check first reported a hash mismatch. That came from a mistyped expected hash in my request; the stored hash equals the hash the checker computed.
- **Gate:** `release_check.py` passes 18 of 18. Catalogue = previous + 4 verified launches, 0 no-age quote changes, 503 verified new prices, no inversions, full coverage. All 12 JS suites pass on the candidate and again on the installed files, and both Python collector tests pass.
- `test_market_refresh.cjs` gains a v6.50 additions block.

## Release

- Version 6.50, cache `rt-buyback-cache-v6-50-launches-20261207`.
- Netlify deploy `6b16cb19f0525fbad54c5343`.
- Live check: rt-buyback-tool.netlify.app serves `_meta.version` 6.50 (2,501 records); sha256 of index.html, phone_db.json and sw.js match the project files.
