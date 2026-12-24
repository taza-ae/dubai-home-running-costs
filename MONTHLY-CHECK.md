# Monthly check

DEWA sets the fuel surcharge for each month and changes its tariff page without notice. DEWA, Salik and Parkin
refuse automated reading or build their pages in the browser, so a person reads them once a month, early in the
month, in an ordinary browser. It takes about ten minutes.

## 1. Run the script

```
python3 tools/check_sources.py
```

The workflow `check sources` runs it on the 4th of every month and opens an issue with the pages that changed, could not be
read or are due for a reading by hand. After reading, set `checked` in `rules/sources.json`.

It re-reads the laws and the u.ae and Dubai Municipality pages and prints the pages to read by hand.

## 2. DEWA slab tariff

Open <https://www.dewa.gov.ae/en/consumer/billing/slab-tariff>, open the browser console (F12) and paste:

```js
const want = ["0 - 2000", "0.230", "0.380", "7.700", "10.120", "Meter Type 3", "Fuel Surcharge - ", "0.060/kWh", "1.100/m³", "5% VAT is applicable"];
const text = document.body.innerText.replace(/\s+/g, " ");
console.table(want.map((p) => ({ phrase: p, found: text.includes(p) })));
console.log(text.match(/Fuel Surcharge - [^.]{0,120}/g));
```

The phrases are the `check` list of `dewa_slab_tariff` in [`rules/sources.json`](rules/sources.json); every one
should be found. The last line shows the fuel surcharge block with its month.

- **Same figures:** add a row for the new month to the fuel surcharge (step 5) and set `checked` on the DEWA records.
- **A figure changed:** close the record with `effective_to` (the first day of the month the new figure applies to),
  add a new version, update the `check` phrase, and add a line to [CHANGELOG.md](CHANGELOG.md).

Then open the [tariff calculator](https://www.dewa.gov.ae/en/consumer/billing/tariff-calculator), choose
Residential, enter 1200 kWh and 18 m³, and compare the totals with the `dewa_calculator` case in
[`tests/vectors.json`](tests/vectors.json) (531.72 at December 2026 rates). If the fuel surcharge changed, update the
five calculator cases from the calculator.

## 3. Salik

Open <https://www.salik.ae/en/Toll-Gates/variable-toll-rates> and <https://www.salik.ae/en/support/FAQs> and run the
same snippet with the `check` lists of `salik_rates` and `salik_faq`. Look at the Ramadan timings before Ramadan.
Check the gate list on <https://www.salik.ae/en/Toll-Gates/toll-gates>: a new gate gets a row in
`tables/salik_gates.csv` and a name in `salik.gates`.

## 4. Parkin

Open <https://www.parkin.ae/variable-parking-tariff> and <https://www.parkin.ae/parking-information> with the `check`
lists of `parkin_variable` and `parkin_zones`. On the parking information page, compare each zone table with
[`tables/parking_tariffs.csv`](tables/parking_tariffs.csv); `tools/make_tables.py` rebuilds that table from a
transcription in the same format as the page.

## 5. Add the month's fuel surcharge

1. Save a copy of the DEWA page in the Internet Archive: <https://web.archive.org/save/https://www.dewa.gov.ae/en/consumer/billing/slab-tariff>.
2. Open the copy and check that it shows the same fuel surcharge as the live page.
3. Run `python3 tools/fuel_surcharge_history.py`, which reads every copy since 2019 and writes the month table, then
   `python3 tools/make_tables.py` and `python3 tools/build.py`.

## 6. Data and release

- Once a quarter, look for a new edition of the RTA parking datasets and the Dubai Municipality community layer on
  <https://data.dubai/>.
- Set `checked` to today on every record whose source you read, run the tests, and publish a release when a figure
  changed.

```
python3 tools/build.py --check
python3 -m unittest discover -s python/tests
node --test js/
```
