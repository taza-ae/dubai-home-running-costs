# Changes

Each release of the data, and below it each change of a figure on an official page or in the law, with its source.
The fuel surcharge of each month on record is in [tables/dewa_fuel_surcharge.csv](tables/dewa_fuel_surcharge.csv).

## Releases

### v1.1.0 (24 December 2026)

- New record `parkin.vat`: 5% VAT is charged on parking from 1 June 2026. The fares in `tables/parking_tariffs.csv`
  include it, and the release before did not say since when.
- `parking_fee` takes a date: `on="2026-05-30"` gives the fare without VAT for zones A to D and their premium forms.
- The source check now runs once a month by itself, compares Parkin's standard fares with ours, says which pages wait for a
  person and writes its outcome to `last_check.json`.
- The sample-month chart uses the colours of the other Taza charts.

### v1.0.1 (17 December 2026)

- First release archived on Zenodo, with a DOI. No change in the data.
- README: short FAQ, BibTeX, links to the editions on other platforms and to the rest of Taza's open data. No data
  changed.
- The sample-month chart has a version for dark mode.

### v1.0.0 (14 December 2026)

First release. 31 records from 17 official sources, read on 13 December 2026: DEWA electricity and water slab tariffs
(water per imperial gallon until February 2025, per m³ since), the fuel surcharge in three versions for electricity
and four for water, and for 42 months between October 2019 and December 2026, meter service charges and VAT; the Dubai
Municipality sewerage fee in four versions (Decree 1/2015, Decree 47/2024) and housing fee; Salik variable tolls with
Ramadan timings, VAT and paired gates; Parkin's charging hours, premium peak hour and zone fares; the parking zone
code; the district cooling bill structure of ECR 6/2021.
Tables of fuel surcharge, parking fares, Dubai Municipality communities, Salik gates and RTA parking fares. Python and
JavaScript libraries with 37 shared test cases, five of them checked against DEWA's own calculator.

## Changes on record

| Date | Record | Change | Source |
|---|---|---|---|
| 2027-01-01 | `dm.sewerage_fee` | 2.0 → 2.8 fils a gallon on public and DM private networks (scheduled). | Decree 47/2024, art. 1 |
| 2026-06-01 | `parkin.vat` | 5% VAT added to parking fees: AED 4 → 4.20, AED 6 → 6.30. | Parkin, second quarter 2026 results, note 32 |
| 2026-06-01 | `salik.vat` | 5% VAT added to Salik tolls: AED 6 → 6.30 at peak, 4 → 4.20 off-peak. | Salik variable toll rates and FAQ |
| 2026-01-01 | `dm.sewerage_fee` | 1.5 → 2.0 fils a gallon. | Decree 47/2024, art. 1 |
| 2025-05-23 | `dewa.*_meter_service_charge` | Meter service charges shown on DEWA's tariff page (first archived copy that shows them). | DEWA slab tariff, archived copies |
| 2025-04-04 | `parkin.*` | Variable parking tariff: peak hours 08–10 and 16–20, premium peak hour AED 6. | Parkin |
| 2025-03-01 | `dewa.water_slabs`, `dewa.water_fuel_surcharge` | Water billed per m³: AED 7.70, 8.80, 10.12 for 0–27, 27–54, over 54 m³; fuel surcharge AED 1.10 per m³. | DEWA news, 9 February 2025 |
| 2025-01-01 | `dm.sewerage_fee` | 1 → 1.5 fils a gallon on public and DM private networks; 0.5 fils on other private networks unchanged. | Decree 47/2024 |
| 2022-08-01 | `dewa.*_fuel_surcharge` | 5 → 6 fils per kWh; 0.4 → 0.5 fils per gallon of water. | DEWA slab tariff, archived copies (month of the first copy that shows it; DEWA gives no date) |
| 2021-01-01 | `dewa.*_fuel_surcharge` | 6.5 → 5 fils per kWh; 0.6 → 0.4 fils per gallon. | as above (first copy that shows it) |
| 2015-03-01 | `dm.sewerage_fee` | Sewerage fee of 1 fil a gallon (0.5 on other private networks). | Decree 1/2015 |
