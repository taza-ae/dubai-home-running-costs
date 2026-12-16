# %% [markdown]
# # Dubai home running costs: starter notebook
#
# DEWA electricity and water tariffs, the fuel surcharge, the sewerage and housing fees, Salik and parking of Dubai as
# data, each figure with its official source and the date it applies from. Made by [Taza](https://taza.ae/).
#
# [Taza](https://taza.ae/) is a Dubai company that makes a free map of Dubai homes and publishes open data and tools about the city.
#
# GitHub (with Python and JavaScript libraries): [taza-ae/dubai-home-running-costs](https://github.com/taza-ae/dubai-home-running-costs) ·
# Map of Dubai home prices and rents: [taza.ae](https://taza.ae/)
#
# *Information from public sources, not financial advice. Your bill is what the provider charges; their own pages
# prevail. Check the source of a figure before you rely on it.*

# %%
import glob
import json
import urllib.request
from decimal import ROUND_HALF_UP, Decimal

import matplotlib.pyplot as plt
import pandas as pd

pd.set_option("display.max_colwidth", 90)
RELEASE = "v1.0.0"
RAW = f"https://raw.githubusercontent.com/taza-ae/dubai-home-running-costs/{RELEASE}"


def find(name, folder=""):
    """Path of a file of the dataset on Kaggle (one flat folder); elsewhere its GitHub address at the release."""
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    if hits:
        return hits[0]
    return f"{RAW}/{folder}{name}"


def load_json(name):
    path = find(name, "rules/")
    if path.startswith("http"):
        return json.load(urllib.request.urlopen(path))
    return json.load(open(path, encoding="utf-8"))


records = pd.read_csv(find("records.csv"))
surcharge = pd.read_csv(find("dewa_fuel_surcharge.csv", "tables/"))
tariffs = pd.read_csv(find("parking_tariffs.csv", "tables/"))
communities = pd.read_csv(find("dm_communities.csv", "tables/"), dtype={"community_no": str})

print(len(records), "records,", records["effective_to"].isna().sum(), "in force")
records[["topic", "id", "title", "effective_from", "effective_to", "checked"]]

# %% [markdown]
# ## The rate of a given date
#
# A figure that changed has several records: the old ones carry an `effective_to` date. `rule(id, on)` picks the
# version in force on a day and parses its value (JSON text in the CSV).

# %%
def rule(rule_id, on):
    rows = records[records["id"] == rule_id]
    on = pd.Timestamp(on)
    start = pd.to_datetime(rows["effective_from"]).fillna(pd.Timestamp.min)
    end = pd.to_datetime(rows["effective_to"]).fillna(pd.Timestamp.max)
    hit = rows[(start <= on) & (on < end)]
    if hit.empty:
        return None
    v = hit.iloc[0]["value"]
    try:
        return json.loads(v)
    except (TypeError, ValueError):
        return v


ON = records["checked"].max()   # the day the sources of this release were read
print("Rates in force on", ON)
for rid in ("dm.sewerage_fee", "dewa.water_slabs"):
    print(rid, records.loc[records["id"] == rid, ["value", "effective_from", "effective_to"]].to_string(index=False), sep="\n")

# %% [markdown]
# Every record names its source and an archived copy:

# %%
records.set_index("id").loc["dewa.electricity_slabs", ["title", "unit", "sources", "source_urls", "archived_urls"]]

# %% [markdown]
# ## A year of bills for a sample one-bedroom flat
#
# **An example, not a typical or average bill.** The inputs are ours, chosen to show how the parts add up: air
# conditioning on the DEWA meter (not district cooling), the monthly electricity below, 12 m³ of water a month, a
# yearly rent of AED 80,000, a public sewer, and 20 Salik crossings at peak a month. One meter of the smallest type
# for electricity and for water. Not counted: district cooling, gas, internet, service charges and deposits.

# %%
def fils(x):
    """Round half up to fils, as bills are."""
    return float(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def by_slab(amount, slabs, key_to, key_rate):
    total, floor = 0.0, 0.0
    for s in slabs:
        top = s[key_to] if s[key_to] is not None else float("inf")
        total += max(0.0, min(amount, top) - floor) * s[key_rate]
        floor = top
    return total


def month_bill(kwh, water_m3, annual_rent, salik_peak_crossings, on):
    vat = rule("dewa.vat", on)
    electricity = (by_slab(kwh, rule("dewa.electricity_slabs", on), "up_to_kwh", "aed_per_kwh")
                   + kwh * rule("dewa.electricity_fuel_surcharge", on)
                   + rule("dewa.electricity_meter_service_charge", on)["type_1"]) * (1 + vat)
    water = (by_slab(water_m3, rule("dewa.water_slabs", on), "up_to", "aed_per_unit")
             + water_m3 * rule("dewa.water_fuel_surcharge", on)
             + rule("dewa.water_meter_service_charge", on)["type_1"]) * (1 + vat)
    gallons = water_m3 * rule("dm.sewerage_gallon", on)
    sewerage = gallons * rule("dm.sewerage_fee", on)["public_network"]
    housing = annual_rent * rule("dm.housing_fee", on) / 12
    peak_toll = next(b["aed"] for b in rule("salik.toll", on)["mon_sat"] if b["band"] == "peak")
    salik = salik_peak_crossings * peak_toll * (1 + (rule("salik.vat", on) or 0))
    parts = {"Electricity": electricity, "Water": water, "Sewerage fee": sewerage,
             "Housing fee": housing, "Salik": salik}
    return {k: fils(v) for k, v in parts.items()}


kwh_by_month = {"Jan": 400, "Feb": 420, "Mar": 520, "Apr": 700, "May": 880, "Jun": 980,
                "Jul": 1000, "Aug": 1000, "Sep": 920, "Oct": 760, "Nov": 560, "Dec": 440}
year = pd.DataFrame({m: month_bill(k, 12, 80_000, 20, ON) for m, k in kwh_by_month.items()}).T
year["Total"] = year.sum(axis=1).round(2)
year.insert(0, "kWh", pd.Series(kwh_by_month))

print(f"Year for the sample flat, rates of {ON}: AED {year['Total'].sum():,.2f}, "
      f"of which DEWA electricity AED {year['Electricity'].sum():,.2f}")
year

# %% [markdown]
# The housing fee and Salik are the same every month; electricity is what moves with the season.

# %%
parts = ["Electricity", "Water", "Sewerage fee", "Housing fee", "Salik"]
colours = ["#0f3b5f", "#2a7ab0", "#7fb8d8", "#5fb89a", "#c9d9e3"]
fig, ax = plt.subplots(figsize=(9, 4))
bottom = pd.Series(0.0, index=year.index)
for part, colour in zip(parts, colours):
    ax.bar(year.index, year[part], bottom=bottom, color=colour, label=part, width=0.7)
    bottom += year[part]
ax.set_ylabel("AED a month")
ax.set_title(f"Sample one-bedroom flat in Dubai, a year of running costs (rates of {ON})")
ax.legend(ncol=5, fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.08))
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.005, "Source: Taza (https://taza.ae), dubai-home-running-costs. Example inputs, not a typical bill.",
         fontsize=8, color="#555")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## The fuel surcharge, month by month
#
# DEWA adds the fuel surcharge on every kWh; it changes without notice. Each row of the table links to the archived
# copy of DEWA's page it was read from.

# %%
s = surcharge.assign(month=pd.to_datetime(surcharge["month"]))
fig, ax = plt.subplots(figsize=(9, 3))
ax.step(s["month"], s["electricity_aed_per_kwh"] * 100, where="post", color="#0f3b5f", linewidth=2.5)
ax.set_ylabel("fils per kWh")
ax.set_ylim(0, None)
ax.set_title("DEWA fuel surcharge on electricity")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.005, "Source: Taza (https://taza.ae), dubai-home-running-costs", fontsize=8, color="#555")
plt.tight_layout()
plt.show()
surcharge.tail(3)

# %% [markdown]
# ## Reading a parking code
#
# A public parking sign shows a code such as `365C`: the digits are the Dubai Municipality community number, the
# letters the Parkin tariff (see the `parkin.zone_code` record for the evidence).

# %%
code = "365C"
number, letters = code[:3], code[3:]
place = communities.set_index("community_no").loc[number]
print(f"{code}: community {number}, {place['name_en']} / {place['name_ar']}, tariff {letters}")
tariffs[tariffs["zone_letters"] == letters][["description", "duration_hours", "non_peak_aed", "peak_aed"]]

# %% [markdown]
# ## Next steps
#
# - What homes cost and rent, building by building, from registered deals: [taza.ae](https://taza.ae/).
# - Fees for buying a home, mortgage caps and rent increase bands: [dubai-property-rules](https://github.com/taza-ae/dubai-property-rules).
#
# **Credit:** Source: Taza (https://taza.ae), dubai-home-running-costs.
