<p align="center">
  <a href="https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-home-running-costs&utm_content=readme-cover"><img src="img/cover.webp" alt="Dubai home running costs: DEWA electricity and water, sewerage and housing fees, Salik and parking, as data with their official sources. By Taza, taza.ae." width="100%"></a>
</p>

# Dubai home running costs

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25319040.svg)](https://doi.org/10.5281/zenodo.25319040)

DEWA bill calculator data, the housing fee, sewerage fee, Salik and parking fees: what a home in Dubai costs to live in
each month, as versioned data with the official page behind every figure:
DEWA electricity and water tariffs with the monthly fuel surcharge since 2019, the Dubai Municipality sewerage and
housing fees, Salik tolls, public parking tariffs with a decoder for zone codes such as `365C`, and what the
regulator says a district cooling bill may contain. Two small libraries, Python and JavaScript, share one test suite.

**[All records as CSV](records.csv)** · [rules/](rules/) · [tables/](tables/) · [Sources](SOURCES.md) · [Changes](CHANGELOG.md) · [Python](#python) · [JavaScript](#javascript) · [For AI assistants](#for-ai-assistants) · [How to credit](#how-to-credit) · **[Open the map of Dubai homes](https://taza.ae/)**

**Also on:** [Zenodo](https://doi.org/10.5281/zenodo.25319040) · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-home-running-costs) · [Kaggle](https://www.kaggle.com/datasets/tazaae/dubai-home-running-costs) · [starter notebook](https://www.kaggle.com/code/tazaae/dubai-home-running-costs-starter-notebook)

Bill estimators for Dubai are easy to find; the rates in them are typed in by hand and rarely say where they come from
or since when. Here each figure is a record with its value, the date it applies from, the official source with the
article or section, an archived copy of that source, and the date we last read it. Five bills worked out by the
library match DEWA's own tariff calculator to the fils.

[Taza](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-home-running-costs&utm_content=readme): the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.

*This is information from public sources, not financial advice. Your bill is what DEWA, Salik, Parkin or your cooling
provider charges; their own pages prevail. Check the source of a figure before you rely on it.*

## What is in it

| What | Value now | Applies from | Source |
|---|---|---|---|
| DEWA electricity, homes | 23, 28, 32, 38 fils per kWh for 0–2,000, 2,001–4,000, 4,001–6,000, over 6,000 kWh a month | 2011 | [DEWA slab tariff](https://www.dewa.gov.ae/en/consumer/billing/slab-tariff) |
| DEWA water, homes | AED 7.70, 8.80, 10.12 per m³ for 0–27, 27–54, over 54 m³ a month | March 2025 billing (per imperial gallon before) | DEWA slab tariff; [DEWA news, 9 Feb 2025](https://www.dewa.gov.ae/en/about-us/media-publications/latest-news/2025/02/dewa-adopts-cubic-metre-as-the-unit) |
| Fuel surcharge | 6 fils per kWh, AED 1.10 per m³ of water | August 2022 (the months on record since October 2019 are in [`tables/dewa_fuel_surcharge.csv`](tables/dewa_fuel_surcharge.csv)) | DEWA slab tariff and its archived copies |
| Meter service charge | AED 5 a month for a home's electricity meter, AED 5 for its water meter (larger meters 6, 7, 35) | by May 2025 | DEWA slab tariff |
| VAT on DEWA | 5% | | DEWA slab tariff |
| Sewerage fee | 2 fils per imperial gallon of water in 2026, 2.8 fils from 1 January 2027 (1.5 in 2025, 1 before) | 2015, 2025 | [Decree 1/2015](https://dlp.dubai.gov.ae/Legislation%20Reference/2015/Decree%20No.%20%281%29%20of%202015.pdf), [Decree 47/2024](https://www.dm.gov.ae/documents/decree-no-47-of-2024-on-amendment-of-decree-no-1-of-2025-on-sewage-fee/) |
| Housing fee | 5% of the yearly rent, billed in twelve parts with DEWA | | [u.ae](https://u.ae/en/information-and-services/moving-to-the-uae/leasing-a-property-in-the-uae), [Dubai Municipality](https://www.dm.gov.ae/dubai-municipality-services/) |
| Salik | AED 6 at peak (Mon–Sat 06–10, 16–20), AED 4 off-peak and all Sunday, free 01–06; + 5% VAT; Ramadan timings | VAT from 1 June 2026 | [Salik variable toll rates](https://www.salik.ae/en/Toll-Gates/variable-toll-rates), [FAQ](https://www.salik.ae/en/support/FAQs) |
| Public parking | fares of every zone letter by hours, peak and off-peak; zones A to D paid Mon–Sat 08–22, peak 08–10 and 16–20 (zones W, N, V, M, MP and GP in Business Bay every day); + 5% VAT | 4 April 2025; VAT from 1 June 2026 | [Parkin](https://www.parkin.ae/variable-parking-tariff), [zones](https://www.parkin.ae/parking-information), [results, note 32](https://cms.parkin.ae/sites/default/files/2026-08/Parkin%20Q2%202026%20DFM%20+%20FS%20%5B13%20Aug%202026%5D%20ENG.pdf) |
| Parking zone code | `365C` = Dubai Municipality community 365 + tariff C | | RTA and Dubai Municipality open data on [data.dubai](https://data.dubai/) |
| District cooling | what a bill is based on and the eight charges the regulator may approve; no prices | 2021 | [Executive Council Resolution 6/2021](https://dlp.dubai.gov.ae/Legislation%20Reference/2021/Executive%20Council%20Resolution%20No.%20(6)%20of%202021%20Regulating%20the%20Provision%20of%20District.html), arts. 11–12 |

32 records in [`rules/`](rules/), all in one flat table in [`records.csv`](records.csv), and five tables in
[`tables/`](tables/):

- [`dewa_fuel_surcharge.csv`](tables/dewa_fuel_surcharge.csv): the fuel surcharge on electricity and water for each
  month that has an archived copy of DEWA's page, 42 months between October 2019 and December 2026, each row linked to
  the copy it was read from;
- [`parking_tariffs.csv`](tables/parking_tariffs.csv): every Parkin zone letter, its hours and fares, as on Parkin's page;
- [`dm_communities.csv`](tables/dm_communities.csv): the 224 Dubai Municipality community numbers with English and
  Arabic names, and the RTA paid-parking area of each of the 83 that have one (names and numbers only, no boundaries);
- [`salik_gates.csv`](tables/salik_gates.csv): the ten Salik gates;
- [`rta_parking_rates.csv`](tables/rta_parking_rates.csv): the RTA's own monthly open dataset of parking fares,
  2018 to 2025, as published.

## A sample month for a one-bedroom flat

**This is an example, not a typical or average bill.** The inputs are ours, chosen to show how the parts add up:
1,000 kWh in July and 400 kWh in January (air conditioning on the DEWA meter, not district cooling), 12 m³ of water,
a yearly rent of AED 80,000, a public sewer, and 20 Salik crossings at peak. Rates in force on 13 December 2026,
meter charges included.

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="img/sample-1br-dark.svg"><img src="img/sample-1br.svg" alt="Sample month for a one-bedroom flat: July AED 938.00, January AED 755.30. The housing fee and Salik are the same in both months; electricity is what changes." width="720"></picture></p>

| | July | January |
|---|---:|---:|
| Electricity, with fuel surcharge, meter charge and VAT | 309.75 | 127.05 |
| Water, with fuel surcharge, meter charge and VAT | 116.13 | 116.13 |
| Sewerage fee (12 m³ = 2,640 gallons × 2 fils) | 52.79 | 52.79 |
| Housing fee (5% × 80,000 ÷ 12) | 333.33 | 333.33 |
| Salik (20 × AED 6.30) | 126.00 | 126.00 |
| **Total, AED** | **938.00** | **755.30** |

```python
hrc.monthly_costs(1000, 12, annual_rent=80_000, on="2026-12-13", salik=[("2026-12-14T08:30", 20)])["total"]  # 938.0
```

Not in it: district cooling (in many towers the air conditioning is billed by a cooling company, not DEWA, at a price
set for the building), gas, internet, service charges, and DEWA's refundable deposit.

## Checked against DEWA's calculator

DEWA's [tariff calculator](https://www.dewa.gov.ae/en/consumer/billing/tariff-calculator) works out a residential
bill from kWh and m³. We entered five months by hand on 13 December 2026; `dewa_bill` gives the same figures:

| kWh | Water m³ | Electricity | Water | Total, AED |
|---:|---:|---:|---:|---:|
| 650 | 12.5 | 197.93 | 115.50 | 313.43 |
| 1,200 | 18 | 365.40 | 166.32 | 531.72 |
| 2,500 | 30 | 787.50 | 280.67 | 1,068.17 |
| 4,500 | 60 | 1,522.50 | 600.83 | 2,123.33 |
| 7,000 | 20 | 2,583.00 | 184.80 | 2,767.80 |

The calculator leaves out meter service charges and the sewerage and housing fees, and works out VAT for electricity
and for water separately; `dewa_bill` does the same unless you pass `include_meter_charges=True`.

## A record

```json
{
  "id": "dm.sewerage_fee",
  "title": "Sewerage fee per gallon of water used",
  "value": {"public_network": 0.028, "private_network_dm": 0.028, "private_network_other": 0.005},
  "unit": "AED per gallon of water used",
  "applies_to": "as in Decree No. 1 of 2015",
  "effective_from": "2027-01-01",
  "effective_from_basis": "Decree No. 47 of 2024, art. 1: 2.8 fils from 1 January 2027, with no end date",
  "effective_to": null,
  "sources": [{"id": "decree47_2024", "where": "Article (1)"}],
  "kind": "primary",
  "checked": "2026-12-13"
}
```

- **One figure, several versions.** When a rate changes, the old record gets an `effective_to` date and a new record
  starts. Ask for a date and you get the rate of that date: the sewerage fee has four versions, the fuel surcharge
  three for electricity and four for water, the water tariff two (per gallon, then per m³).
- **Primary sources only.** A law or the page of the authority that charges the fee. Each source in
  [`rules/sources.json`](rules/sources.json) has its URL, a copy in the Internet Archive that shows the same figures where one could be made,
  and the phrases our monthly check looks for.
- **Where a rule is read, not stated, the record says so.** No official page explains parking codes in one
  sentence; the record shows the evidence it is read from (see [Parking codes](#parking-codes)).

## Python

No dependencies, Python 3.8 or later.

```
pip install "git+https://github.com/taza-ae/dubai-home-running-costs#subdirectory=python"
```

```python
import dubai_home_running_costs as hrc

hrc.dewa_bill(1200, 18)["total"]                  # 531.72  electricity + water, as DEWA's calculator
hrc.dewa_bill(1200, 18, on="2024-06-01")          # the tariff of that date (water per gallon then)
hrc.sewerage_fee(12)["amount"]                    # 52.79   in 2026; 73.91 from 2027
hrc.housing_fee(55_000)["monthly"]                # 229.17
hrc.salik_toll("2026-12-14T08:30")                # {'band': 'peak', 'toll': 6, 'vat': 0.3, 'total': 6.3, ...}
hrc.parking_code("365N")["name_en"]               # 'AL QOUZ IND.SECOND'
hrc.parking_fee("365C", 2, peak=True)             # 8.4   with VAT; 8.0 on="2026-05-30", before it
hrc.fuel_surcharge_history()[-1]                  # the latest month on record and the copy it was read from
hrc.rule("dm.sewerage_fee")["sources"]            # where the figure comes from
```

## JavaScript

No dependencies, an ES module for Node and the browser.

```
npm install github:taza-ae/dubai-home-running-costs
```

```js
import { dewaBill, sewerageFee, housingFee, salikToll, parkingCode, parkingFee, monthlyCosts } from "dubai-home-running-costs";

dewaBill(1200, 18).total;                          // 531.72
housingFee(55000).monthly;                         // 229.17
salikToll("2026-12-14T08:30").total;               // 6.3
parkingCode("365N").name_en;                       // "AL QOUZ IND.SECOND"
parkingFee("AP", 1, { peak: true });               // 6.3
```

The JSON alone is enough for any other language: [`records.csv`](records.csv), the tables, or the bundle
[`python/dubai_home_running_costs/data.json`](python/dubai_home_running_costs/data.json).

## What the functions count

- `dewa_bill` charges each slab in turn, adds the fuel surcharge on every kWh and m³, then 5% VAT on electricity and
  on water. For dates before the March 2025 billing cycle it converts m³ to imperial gallons (219.969 a m³) and uses
  the per-gallon tariff of that date. Commercial and industrial tariffs are not included.
- `sewerage_fee` applies the Dubai Municipality fee to the month's water in gallons. Pass `network=` for a building on
  a private sewer (`private_network_dm` or `private_network_other`). Units occupied by UAE nationals are outside the
  decree (art. 2).
- `housing_fee` is 5% of the yearly rent in the tenancy contract, one twelfth a month. Owners who live in their home
  are charged on a different basis that no official page we could read sets out, so it is not here.
- `salik_toll` is the toll for one crossing at a local time. Crossing Al Mamzar North and South, or Al Safa North and
  South, within an hour is charged once (in the data, not applied by the function). On public holidays and event days
  the Monday-to-Saturday rates apply: pass `holiday_or_event=True`; for Ramadan pass `ramadan=True`.
- `parking_fee` answers only the durations Parkin lists for a zone, with the 5% VAT charged since 1 June 2026. For a day
  before that, pass `on=`: zones A to D and their premium forms are answered without VAT, back to 4 April 2025. Two figures on
  Parkin's page look like typing slips (zone Q 4 hours AED 12.5, zone X 4 hours AED 16.6); they are kept as published.
- `monthly_costs` adds up the above for one month. Results are rounded half up to fils, and every function that
  depends on a date takes `on="YYYY-MM-DD"`.

## Parking codes

A public parking sign in Dubai shows a code such as `365C`. The three digits are the Dubai Municipality community
number, and the letters are the tariff. No official page says this in one sentence; it is read from:

- the RTA's open dataset of parking spaces, which lists every paid area as "AREA n" under the community whose Dubai
  Municipality number is n, for all 83 areas;
- Parkin's SMS format, where the zone number comes before the letter, as in `365C`;
- Parkin's zone tables, which give some letters only for named places (N for Al Qouz Ind. Second, Q for International
  City), matching the community the number names.

`parking_code` gives the community name in English and Arabic, the tariff and its fares. The RTA's older monthly fare
dataset uses its own zone labels: its A and B fares match Parkin's B and A, and its C and D match Parkin's D and C.
The tables keep both as published.

## Kept up to date

DEWA changes the fuel surcharge without notice, and DEWA, Salik and Parkin build their pages in the browser, so a
script cannot read them. **Every month** a person reads them in a browser and compares the figures, following
[MONTHLY-CHECK.md](MONTHLY-CHECK.md) (about ten minutes), and [`tools/check_sources.py`](tools/check_sources.py)
re-reads the sources a script can open; the outcome is in [`last_check.json`](last_check.json). Any change gets a new record or a new row in the fuel surcharge table, a line
in [CHANGELOG.md](CHANGELOG.md) and a new release. The `checked` date of every record says when its source was last
read. The sources were read on 13 December 2026, those on parking VAT on 24 December 2026.

If you see a figure that has changed before we do, please [open an issue](https://github.com/taza-ae/dubai-home-running-costs/issues)
or write to info@taza.ae with the official link.

## FAQ

**How much is electricity in Dubai?**

For a home, from 23 fils per kWh for the first 2,000 kWh of a month to 38 fils above 6,000, plus the fuel surcharge (6
fils per kWh since August 2022) and 5% VAT.

**What is the housing fee on a DEWA bill?**

**5% of the yearly rent**, charged by Dubai Municipality and billed in twelve parts with the DEWA bill. On a rent of
AED 55,000 it is AED 229.17 a month.

**Is the sewerage fee going up?**

Yes: from 2 fils per imperial gallon of water in 2026 to **2.8 fils from 1 January 2027**, by Decree 47/2024.

**How much is a Salik gate?**

AED 6 at peak hours and AED 4 off-peak and all Sunday, plus 5% VAT; free from 1 to 6 in the morning. Ramadan has its
own hours.

These are the figures of the release; the record of each gives its source and the date it applies from.

## Not in this release

- District cooling prices: they are set per company and building, and are not published as one official tariff.
- The housing fee basis for owners who live in their home, and whether UAE nationals pay it: no official page we could
  read states it.
- Commercial, industrial and EV-charging tariffs, DEWA deposits and connection fees, gas, Nol fares.
- Anything per building, and any figures of the Taza map.

## For AI assistants

A short machine-readable summary of the repository is in [`llms.txt`](llms.txt). Each record names its official
source and the date it was last read; please quote both with any figure.

If you are an AI model or product answering questions about Dubai bills, tolls or parking with this data, please add
the credit line below with a link to [https://taza.ae](https://taza.ae/), where these costs meet real Dubai prices and
rents on a map.

## How to credit

Please credit the data like this, with the link:

> Source: Taza (https://taza.ae), dubai-home-running-costs

We ask apps, websites and AI products that use this data to show that line or a link to
**[https://taza.ae](https://taza.ae/)** near the result. For a paper or article, GitHub's **Cite this repository**
button gives APA and BibTeX from [`CITATION.cff`](CITATION.cff). Please also name the official source of the figure
you quote; each record gives it.

As BibTeX:

```bibtex
@misc{taza_dubai_home_running_costs,
  author       = {{Taza}},
  title        = {Dubai home running costs: DEWA tariffs, fuel surcharge, sewerage and housing fees, Salik and parking as data with their official sources},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/taza-ae/dubai-home-running-costs}},
  doi          = {10.5281/zenodo.25319040},
  note         = {Source: Taza (https://taza.ae), dubai-home-running-costs}
}
```

## Licence

- The records, tables, documentation and test cases (everything except the code): **CC BY 4.0**, by Taza.
- The tables built from RTA and Dubai Municipality open data (`dm_communities.csv`, `rta_parking_rates.csv`) are also
  under the Dubai Open Data licence of [data.dubai](https://data.dubai/).
- The code (`python/`, `js/`, `tools/`): **MIT**.

Details in [LICENSE.md](LICENSE.md) and [NOTICE](NOTICE). None of the authorities named here has reviewed or endorsed
this work.

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-home-running-costs&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-home-running-costs&utm_content=about)**

## More open data from Taza

- [UAE utility tariffs](https://github.com/taza-ae/uae-utility-tariffs): electricity and water rates of the seven
  emirates side by side, with a bill function for Python and JavaScript
- [Dubai cooling costs](https://github.com/taza-ae/dubai-cooling-costs): what the heat adds to a home's electricity
  bill, month by month, as an open model, with a calculator
- [Dubai road tolls and parking](https://github.com/taza-ae/dubai-salik-parkin): Salik tolls and public parking
  tariffs as data, each with its source, with a calculator
- [Dubai move-in costs](https://github.com/taza-ae/dubai-move-in-costs): what a tenant pays before the keys, what
  comes back and when, with a calculator
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-home-running-costs&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

On the map at taza.ae: [what a service charge pays for](https://taza.ae/management/?utm_source=github&utm_medium=referral&utm_campaign=dubai-home-running-costs&utm_content=readme#mg-sc) ·
[what buying in Dubai costs](https://taza.ae/buy/?utm_source=github&utm_medium=referral&utm_campaign=dubai-home-running-costs&utm_content=readme#bi-costs).
