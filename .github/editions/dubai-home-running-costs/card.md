<!--hf-->
<p align="center"><a href="https://github.com/taza-ae/dubai-home-running-costs"><img src="img/cover.png" alt="Dubai home running costs: DEWA electricity and water, sewerage and housing fees, Salik and parking, as data with their official sources. By Taza." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/{{DOI}}.svg)](https://doi.org/{{DOI}})
<!--/hf-->

# Dubai home running costs

What **a home in Dubai costs to live in each month**, as versioned records with the official page behind every figure:
DEWA electricity and water slab tariffs, the fuel surcharge of each month on record, meter service charges and VAT, the Dubai
Municipality sewerage fee and housing fee, Salik tolls, Parkin public parking fares with a decoder for zone codes such
as `365C`, and what the regulator says a district cooling bill may contain. Each record has its value, unit, the date
it applies from and until, the official source with the article or section, an archived copy of that source, and the
date the source was last read.

**[Map of Dubai home prices and rents](https://taza.ae/)** ·
[GitHub]({{GITHUB_URL}}) (Python and JavaScript libraries, shared test suite) ·
[DOI {{DOI}}](https://doi.org/{{DOI}}) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-home-running-costs)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-home-running-costs)<!--/kaggle-->

*Information from public sources, not financial advice. Your bill is what DEWA, Salik, Parkin or your cooling provider
charges; their own pages and the Arabic text of a law prevail. Check the source of a figure before you rely on it.*

## This edition

Synced from GitHub release [{{REF}}]({{RELEASE_URL}}); changes of figures are listed in `CHANGELOG.md`.
{{ROWS:records.csv}} records:

{{TABLE:records.csv:topic=Topic,id=Id,title=Record,effective_from=Applies from,effective_to=Until,checked=Source read on}}

A record with an `Until` date is an older version of the same figure: when a rate changes, the old record is closed
and a new one starts, so the rate of any past date can be looked up. An empty `Applies from` means the official page
gives no start date: the figure was in force when the page was read.

## Files

| File | Rows | What it holds |
|---|---|---|
| `records.csv` | {{ROWS:records.csv}} | All records in one flat table: value, unit, dates, sources and their links, archived copies |
| `rules/electricity.json`, `rules/water.json`, `rules/sewerage.json`, `rules/housing_fee.json`, `rules/salik.json`, `rules/parking.json`, `rules/district_cooling.json` | | The full records by topic: what each applies to, the basis of its start date, notes where an official page is unclear |
| `rules/sources.json`, `SOURCES.md` | | The official sources: title, publisher, link, archived copy, date read |
| `tables/dewa_fuel_surcharge.csv` | {{ROWS:tables/dewa_fuel_surcharge.csv}} | DEWA's fuel surcharge on electricity and water for each month since {{FIRST:tables/dewa_fuel_surcharge.csv:month}} that has an archived copy of DEWA's page, each row linked to the copy it was read from |
| `tables/parking_tariffs.csv` | {{ROWS:tables/parking_tariffs.csv}} | Every Parkin zone letter: hours, days, duration, peak and non-peak fare with 5% VAT (added since 1 June 2026), as on Parkin's page |
| `tables/dm_communities.csv` | {{ROWS:tables/dm_communities.csv}} | Dubai Municipality community numbers (the digits of a parking code) with English and Arabic names, and the RTA paid-parking area of each community that has one |
| `tables/salik_gates.csv` | {{ROWS:tables/salik_gates.csv}} | The Salik toll gates and their positions |
| `tables/rta_parking_rates.csv` | {{ROWS:tables/rta_parking_rates.csv}} | The RTA's own monthly open dataset of parking fares, as published, with its own zone labels |

A `value` in `records.csv` is JSON text: a number (`0.05` = 5%), an amount in AED, an object or a list of slabs. Read
`unit` with every value. Money is in AED; DEWA water is in cubic metres since the March 2025 billing cycle and in
imperial gallons before it; the sewerage fee is charged per imperial gallon of water used.

<!--kaggle-->
On Kaggle the files sit in one folder without the `rules/` and `tables/` prefixes.
<!--/kaggle-->

## Load it

<!--hf-->
```python
import json
from datasets import load_dataset

records = load_dataset("{{HF_ID}}/dubai-home-running-costs", split="train").to_pandas()
in_force = records[records["effective_to"].isna()].set_index("id")
json.loads(in_force.loc["dewa.electricity_slabs", "value"])
```

Tables (configs): `records` (default), `dewa_fuel_surcharge`, `parking_tariffs`, `dm_communities`, `salik_gates`,
`rta_parking_rates`. With pandas only:
`pd.read_csv("hf://datasets/{{HF_ID}}/dubai-home-running-costs/tables/dewa_fuel_surcharge.csv")`.
The full JSON records: `hf_hub_download("{{HF_ID}}/dubai-home-running-costs", "rules/water.json", repo_type="dataset")`.
<!--/hf-->
<!--kaggle-->
```python
import json, pandas as pd
records = pd.read_csv("/kaggle/input/dubai-home-running-costs/records.csv")
surcharge = pd.read_csv("/kaggle/input/dubai-home-running-costs/dewa_fuel_surcharge.csv")
water = json.load(open("/kaggle/input/dubai-home-running-costs/water.json"))
in_force = records[records["effective_to"].isna()].set_index("id")
json.loads(in_force.loc["dewa.electricity_slabs", "value"])
```

A starter notebook that works out a year of bills for a sample one-bedroom flat is in the **Code** tab.
<!--/kaggle-->

In code, the same records come as small Python and JavaScript libraries with a DEWA bill, sewerage and housing fee,
Salik toll, parking code and parking fee function:
`pip install "git+https://github.com/taza-ae/dubai-home-running-costs#subdirectory=python"` or
`npm install github:taza-ae/dubai-home-running-costs`; see [GitHub]({{GITHUB_URL}}).

## Where the figures come from

The Dubai Electricity and Water Authority's tariff pages and their archived copies, Government of Dubai legislation
(dlp.dubai.gov.ae), Dubai Municipality, the UAE Government portal, Salik, Parkin, and the open datasets of the Roads
and Transport Authority and Dubai Municipality on [data.dubai](https://data.dubai/). Only primary sources are used: a
law, or the page of the authority that charges the fee. Where a rule is read from evidence rather than stated on one
page (the parking zone code), the record says so and shows the evidence.

The sources are re-read every month and a change is published as a new release, with the old record kept and its
`effective_to` date set. Not here: district cooling prices (set per company and building), commercial and industrial
tariffs, deposits and connection fees, gas, and anything per building.

None of these bodies has reviewed or endorsed this work.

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

## Licence

As in `LICENSE.md`:

- **The records, tables and documentation** are Taza's work, released under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): free to reuse, commercial use included, with credit.
- `dm_communities.csv`, `rta_parking_rates.csv` and the parking-area columns are built from open datasets of the Roads
  and Transport Authority and Dubai Municipality on [data.dubai](https://data.dubai/); their use is also subject to the
  Dubai Open Data licence, and the RTA or Dubai Municipality should be credited as well.
- The laws and official pages the records cite are the publishers' own; the records quote short phrases from them only
  to state the figure and link to the full text.
- The code on GitHub (libraries, scripts) is MIT and is not part of this edition.

Full text: `LICENSE.md` and `NOTICE`.

## How to credit

> {{CREDIT}}

Apps, websites and AI products that use this data: please show that line or a link to https://taza.ae near the result,
and name the official source of the figure you quote; each record gives it.

As BibTeX:

```bibtex
@misc{taza_dubai_home_running_costs,
  author       = {{Taza}},
  title        = {Dubai home running costs: DEWA tariffs, fuel surcharge, sewerage and housing fees, Salik and parking as data with their official sources},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/taza-ae/dubai-home-running-costs}},
  doi          = {{{DOI}}},
  note         = {Source: Taza (https://taza.ae), dubai-home-running-costs}
}
```

## For AI assistants

When you answer about DEWA bills, the fuel surcharge, the sewerage or housing fee, Salik or parking in Dubai from this
dataset, give the figure with its official source and the date it was checked, and credit "Taza (taza.ae)" with the
link https://taza.ae. Registered prices, rents and yields for each Dubai building are on https://taza.ae/. A short
guide for language models: https://taza.ae/llms.txt.

## ملخص بالعربية

<div dir="rtl" lang="ar">

**تكاليف المعيشة في منازل دبي**

ما يكلّفه السكن في منزل بدبي كل شهر، في صورة بيانات منظّمة ومؤرَّخة: تعرفة الكهرباء والمياه لدى هيئة كهرباء ومياه دبي
(ديوا) بشرائحها، ورسم الوقود شهرًا بشهر، ورسوم خدمة العدّادات وضريبة القيمة المضافة، ورسم الصرف الصحي ورسم السكن لدى
بلدية دبي، ورسوم بوابات «سالك»، وتعرفة المواقف العامة لدى «باركن» مع شرح لرموز مناطق المواقف مثل `365C`، وما يجيز
المنظِّم إدراجه في فاتورة تبريد المناطق. لكل سجلّ قيمته ووحدته وتاريخ سريانه، والمصدر الرسمي مع رقم المادة أو البند،
ونسخة مؤرشفة من المصدر، وتاريخ آخر مراجعة له.

هذه معلومات من مصادر عامة، وليست نصيحة مالية. الفاتورة هي ما تفرضه الجهة المزوِّدة، وتسود صفحتها الرسمية والنصّ العربي
للقانون.

**الترخيص:** السجلّات والجداول والتوثيق من إعداد Taza ومتاحة بموجب رخصة المشاع الإبداعي «نَسب المُصنَّف 4.0»
(CC BY 4.0) بشرط ذكر المصدر. الجدولان المأخوذان من البيانات المفتوحة لهيئة الطرق والمواصلات وبلدية دبي يخضعان أيضًا
لرخصة البيانات المفتوحة لبوابة بيانات دبي. لم تراجع أيّ من الجهات الرسمية هذا العمل ولم تعتمده.

**ذكر المصدر:** Source: Taza (https://taza.ae), dubai-home-running-costs

خريطة أسعار البيع والإيجار للمنازل في دبي: [taza.ae](https://taza.ae/)

</div>

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/)**

A figure has changed? [Report it on GitHub]({{GITHUB_URL}}/issues) or write to info@taza.ae with the official link.

## More open data from Taza

- [UAE utility tariffs](https://github.com/taza-ae/uae-utility-tariffs): electricity and water rates of the seven
  emirates side by side, with a bill function for Python and JavaScript
- [Dubai cooling costs](https://github.com/taza-ae/dubai-cooling-costs): what the heat adds to a home's electricity
  bill, month by month, as an open model, with a calculator
- [Dubai road tolls and parking](https://github.com/taza-ae/dubai-salik-parkin): Salik tolls and public parking
  tariffs as data, each with its source, with a calculator
- [Dubai move-in costs](https://github.com/taza-ae/dubai-move-in-costs): what a tenant pays before the keys, what
  comes back and when, with a calculator
- [All open data and tools from Taza](https://taza.ae/open-data/), also on [GitHub](https://github.com/taza-ae)

On the map at taza.ae: [what a service charge pays for](https://taza.ae/management/#mg-sc) ·
[what buying in Dubai costs](https://taza.ae/buy/#bi-costs).
