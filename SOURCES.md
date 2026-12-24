# Sources

Every official source behind the records, with the records it backs. Built by `tools/build.py` from
[`rules/sources.json`](rules/sources.json); do not edit by hand. The Arabic text of a law prevails over its English
translation. 'Read by a person' marks a page that refuses automated reading or builds its text in the browser: it is
checked by hand every month ([MONTHLY-CHECK.md](MONTHLY-CHECK.md)). An archived copy is listed where the Internet
Archive holds one that shows the same figures as the live page when we read it.

## Slab Tariff (electricity, water, meter service charge, fuel surcharge)

- Publisher: Dubai Electricity and Water Authority (DEWA)
- Address: <https://www.dewa.gov.ae/en/consumer/billing/slab-tariff>
- Archived copy: <https://web.archive.org/web/20261207220947/https://www.dewa.gov.ae/en/consumer/billing/slab-tariff> (2026-12-07)
- Date: page last updated 16 May 2026; fuel surcharge block labelled December 2026
- Language: English
- Last read: 2026-12-13, by a person in a browser
- Backs: `dewa.electricity_fuel_surcharge`, `dewa.electricity_meter_service_charge`, `dewa.electricity_slabs`, `dewa.vat`, `dewa.water_fuel_surcharge`, `dewa.water_meter_service_charge`, `dewa.water_slabs`

## Slab Tariff page as kept by the Internet Archive, every copy since October 2019 (source of the fuel surcharge history)

- Publisher: Dubai Electricity and Water Authority (DEWA); copies by the Internet Archive
- Address: <https://web.archive.org/web/2019*/https://www.dewa.gov.ae/en/consumer/billing/slab-tariff>
- Date: copies of 24 October 2019 to 7 December 2026
- Language: English
- Last read: 2026-12-13, by a person in a browser
- Backs: `dewa.electricity_fuel_surcharge`, `dewa.electricity_meter_service_charge`, `dewa.electricity_slabs`, `dewa.water_fuel_surcharge`, `dewa.water_meter_service_charge`, `dewa.water_slabs`
- Note: Each row of tables/dewa_fuel_surcharge.csv links the dated copy it was read from.

## Tariff Calculator

- Publisher: Dubai Electricity and Water Authority (DEWA)
- Address: <https://www.dewa.gov.ae/en/consumer/billing/tariff-calculator>
- Archived copy: <https://web.archive.org/web/20261201142408/https://www.dewa.gov.ae/en/consumer/billing/tariff-calculator> (2026-12-01)
- Language: English
- Last read: 2026-12-13, by a person in a browser
- Note: Used to verify the code: five consumption pairs were entered by hand on 13 December 2026 and the results copied into tests/vectors.json (cases marked 'dewa_calculator'). An archive cannot keep a calculator's answers.

## DEWA adopts cubic metre as the unit to measure water consumption instead of the imperial gallon starting from March 2025 billing cycle (news, 9 February 2025)

- Publisher: Dubai Electricity and Water Authority (DEWA)
- Address: <https://www.dewa.gov.ae/en/about-us/media-publications/latest-news/2025/02/dewa-adopts-cubic-metre-as-the-unit>
- Date: 2025-02-09
- Language: English
- Last read: 2026-12-13, by a person in a browser
- Backs: `dewa.water_slabs`, `dm.sewerage_gallon`

## Decree No. (1) of 2015 Concerning the Sewerage Fee in the Emirate of Dubai

- Publisher: Dubai Legislation Portal (Supreme Legislation Committee)
- Address: <https://dlp.dubai.gov.ae/Legislation%20Reference/2015/Decree%20No.%20%281%29%20of%202015.pdf>
- Date: 2015-02-03
- Language: English translation; the Arabic text prevails
- Last read: 2026-12-13
- Backs: `dm.sewerage_fee`, `dm.sewerage_gallon`

## Decree No. (47) of 2024 amending Decree No. (1) of 2015 concerning the sewerage fee (Official Gazette No. 688, 13 November 2024)

- Publisher: Dubai Municipality (document library)
- Address: <https://www.dm.gov.ae/documents/decree-no-47-of-2024-on-amendment-of-decree-no-1-of-2025-on-sewage-fee/>
- Archived copy: <https://web.archive.org/web/20260607050201/https://www.dm.gov.ae/documents/decree-no-47-of-2024-on-amendment-of-decree-no-1-of-2025-on-sewage-fee/> (2026-06-07)
- Date: 2024-07-10
- Language: Arabic (official text; no English version is published)
- Last read: 2026-12-13
- Backs: `dm.sewerage_fee`
- Note: The page links the Gazette PDF on dmpmedia.dm.gov.ae (uploads/2024/12). The page title says 'Decree No. (1) of 2025'; the decree itself amends Decree No. (1) of 2015.

## Leasing a property in the UAE

- Publisher: The UAE Government portal (u.ae)
- Address: <https://u.ae/en/information-and-services/moving-to-the-uae/leasing-a-property-in-the-uae>
- Archived copy: <https://web.archive.org/web/20261213194325/https://u.ae/en/information-and-services/moving-to-the-uae/leasing-a-property-in-the-uae> (2026-12-13)
- Language: English
- Last read: 2026-12-13
- Backs: `dm.housing_fee`

## Dubai Municipality Services: Adjust Housing Fees

- Publisher: Dubai Municipality
- Address: <https://www.dm.gov.ae/dubai-municipality-services/>
- Archived copy: <https://web.archive.org/web/20260611125719/https://www.dm.gov.ae/dubai-municipality-services/> (2026-06-11)
- Language: English
- Last read: 2026-12-13
- Backs: `dm.housing_fee`

## Variable Toll Rates

- Publisher: Salik Company PJSC (Dubai's toll gate operator)
- Address: <https://www.salik.ae/en/Toll-Gates/variable-toll-rates>
- Language: English
- Last read: 2026-12-13, by a person in a browser
- Backs: `salik.toll`, `salik.vat`

## Toll Locations (gate names and map positions)

- Publisher: Salik Company PJSC
- Address: <https://www.salik.ae/en/Toll-Gates/toll-gates>
- Language: English
- Last read: 2026-12-13, by a person in a browser
- Backs: `salik.gates`

## FAQs (Tolls & Charges)

- Publisher: Salik Company PJSC
- Address: <https://www.salik.ae/en/support/FAQs>
- Language: English
- Last read: 2026-12-13, by a person in a browser
- Backs: `salik.paired_gates`, `salik.toll`

## Variable parking tariff

- Publisher: Parkin Company PJSC (Dubai's public parking operator)
- Address: <https://www.parkin.ae/variable-parking-tariff>
- Language: English
- Last read: 2026-12-13, by a person in a browser
- Backs: `parkin.charging_hours`, `parkin.premium_peak_hour`

## General parking information: the zone fares as plain text

- Publisher: Parkin Company PJSC
- Address: <https://cms.parkin.ae/en/general-parking-information>
- Language: English
- Last read: 2026-12-24
- Note: The same fares as on the parking information page, on a page that a script can open. The monthly check reads the phrases below.

## Second quarter 2026 results and interim financial statements

- Publisher: Parkin Company PJSC
- Address: <https://cms.parkin.ae/sites/default/files/2026-08/Parkin%20Q2%202026%20DFM%20+%20FS%20%5B13%20Aug%202026%5D%20ENG.pdf>
- Date: 2026-08-13
- Language: English
- Last read: 2026-12-24
- Backs: `parkin.vat`

## Press release: parking tariffs and VAT from 1 June 2026

- Publisher: Parkin Company PJSC, carried by Zawya
- Address: <https://www.zawya.com/en/press-release/companies-news/parkin-aligns-parking-tariffs-with-uae-vat-requirements-effective-june-2026-337732>
- Date: 2026-05-22
- Language: English
- Last read: 2026-12-24
- Backs: `parkin.vat`

## Parking Information: SMS guide and parking zones info

- Publisher: Parkin Company PJSC
- Address: <https://www.parkin.ae/parking-information>
- Language: English
- Last read: 2026-12-13, by a person in a browser
- Backs: `parkin.charging_hours`, `parkin.sms_charge`, `parkin.zone_code`, `parkin.zone_tariffs`

## Number of parking spaces per zone (open dataset, load of 4 November 2025)

- Publisher: Roads and Transport Authority (RTA), Dubai Pulse / data.dubai
- Address: <https://data.dubai/>
- Date: 2025-11-04
- Language: English and Arabic
- Licence: Dubai Open Data Licence
- Last read: 2026-12-13, by a person in a browser
- Backs: `parkin.zone_code`
- Note: Columns community_name_ar, community_name_en, community_num, parking_area ('AREA 365'), park_spaces_count. Downloaded with a data.dubai account; the portal has no stable per-dataset address for anonymous readers.

## Parking rates (open dataset, monthly tables January 2018 to August 2025)

- Publisher: Roads and Transport Authority (RTA), Dubai Pulse / data.dubai
- Address: <https://data.dubai/>
- Date: 2025-09-09
- Language: English
- Licence: Dubai Open Data Licence
- Last read: 2026-12-13, by a person in a browser

## Community (Dubai Municipality community layer, edition of 15 October 2026): number and English and Arabic name of each community

- Publisher: Dubai Municipality, data.dubai
- Address: <https://data.dubai/>
- Date: 2026-10-15
- Language: English and Arabic
- Licence: Dubai Open Data Licence
- Last read: 2026-12-13, by a person in a browser
- Backs: `parkin.zone_code`
- Note: Only the number and the two names are used. The community boundaries are not included in this repository.

## Executive Council Resolution No. (6) of 2021 Regulating the Provision of District Cooling Services in the Emirate of Dubai

- Publisher: Dubai Legislation Portal (Supreme Legislation Committee)
- Address: <https://dlp.dubai.gov.ae/Legislation%20Reference/2021/Executive%20Council%20Resolution%20No.%20(6)%20of%202021%20Regulating%20the%20Provision%20of%20District.html>
- Date: 2021-03-04
- Language: English translation; the Arabic text prevails
- Last read: 2026-12-13
- Backs: `rsb.district_cooling_bill_items`, `rsb.district_cooling_tariff_basis`, `sce.district_cooling_charges`
