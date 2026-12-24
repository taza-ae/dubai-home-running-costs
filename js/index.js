// What a home in Dubai costs to run: DEWA electricity and water, the sewerage fee, the housing fee,
// Salik tolls and public parking, from cited official records.
// Source: Taza (https://taza.ae), dubai-home-running-costs, CC BY 4.0. Code: MIT.
import data from "./data.js";

export { data };
export const GALLONS_PER_M3 = 219.969; // imperial gallons in a cubic metre (1 gallon = 4.54609 litres)
const CODE = /^\s*(\d{3})\s*([A-Za-z]{1,2})\s*$/;

const today = () => new Date().toISOString().slice(0, 10);

// Round half up to fils, after clearing binary noise beyond the sixth decimal (same as the Python library).
export function r2(x) {
  const micro = Math.round(x * 1e6);
  return (Math.sign(micro) * Math.floor((Math.abs(micro) + 5000) / 10000)) / 100;
}

export function rule(id, on = today()) {
  for (const r of data.rules) {
    if (r.id !== id) continue;
    const start = r.effective_from, end = r.effective_to;
    if ((start === null || start <= on) && (end === null || on < end)) return r;
  }
  throw new Error(`no record ${id} in force on ${on}`);
}

export function source(id) {
  return data.sources[id];
}

function bands(qty, slabs) {
  const lines = [];
  let lower = 0;
  for (const s of slabs) {
    const rate = s.aed_per_kwh ?? s.aed_per_unit;
    const upper = s.up_to_kwh !== undefined ? s.up_to_kwh : s.up_to;
    const top = upper === null ? qty : Math.min(qty, upper);
    const used = Math.max(0, top - lower);
    lines.push({ from: lower, to: upper, quantity: Math.round(used * 1e6) / 1e6, rate, amount: r2(used * rate) });
    if (upper === null || qty <= upper) break;
    lower = upper;
  }
  return lines;
}

function section(lines, vatRate) {
  const subtotal = r2(lines.reduce((s, l) => s + l.amount, 0));
  const vat = r2(subtotal * vatRate);
  return { lines, subtotal, vat, total: r2(subtotal + vat) };
}

// A residential DEWA electricity and water bill for one month, as DEWA's tariff calculator works it out.
export function dewaBill(kwh, waterM3, { on = today(), includeMeterCharges = false, electricityMeterType = 1, waterMeterType = 1 } = {}) {
  const vat = rule("dewa.vat", on).value;
  const eLines = bands(kwh, rule("dewa.electricity_slabs", on).value).map((l) => ({ ...l, item: "electricity slab" }));
  const fs = rule("dewa.electricity_fuel_surcharge", on).value;
  eLines.push({ item: "electricity fuel surcharge", quantity: kwh, rate: fs, amount: r2(kwh * fs) });
  const slabs = rule("dewa.water_slabs", on);
  const qty = slabs.measure === "m3" ? waterM3 : waterM3 * GALLONS_PER_M3;
  const wLines = bands(qty, slabs.value).map((l) => ({ ...l, item: "water slab" }));
  const wfs = rule("dewa.water_fuel_surcharge", on).value;
  wLines.push({ item: "water fuel surcharge", quantity: Math.round(qty * 1e6) / 1e6, rate: wfs, amount: r2(qty * wfs) });
  if (includeMeterCharges) {
    const em = rule("dewa.electricity_meter_service_charge", on).value[`type_${electricityMeterType}`];
    const wm = rule("dewa.water_meter_service_charge", on).value[`type_${waterMeterType}`];
    eLines.push({ item: "electricity meter service charge", quantity: 1, rate: em, amount: em });
    wLines.push({ item: "water meter service charge", quantity: 1, rate: wm, amount: wm });
  }
  const electricity = section(eLines, vat), water = section(wLines, vat);
  return { on, electricity, water, water_measure: slabs.measure, total: r2(electricity.total + water.total) };
}

// Dubai Municipality sewerage fee for a month's water (m³ converted to imperial gallons).
export function sewerageFee(waterM3, { on = today(), network = "public_network", occupantIsUaeNational = false } = {}) {
  const gallons = waterM3 * GALLONS_PER_M3;
  if (occupantIsUaeNational) return { on, gallons: Math.round(gallons * 1000) / 1000, rate: 0, amount: 0 };
  const rate = rule("dm.sewerage_fee", on).value[network];
  return { on, gallons: Math.round(gallons * 1000) / 1000, rate, amount: r2(gallons * rate) };
}

// Dubai Municipality housing fee: 5% of the yearly rent, billed monthly on the DEWA bill.
export function housingFee(annualRent, { on = today() } = {}) {
  const rate = rule("dm.housing_fee", on).value;
  return { rate, annual: r2(annualRent * rate), monthly: r2((annualRent * rate) / 12) };
}

const minutes = (hhmm) => Number(hhmm.slice(0, 2)) * 60 + Number(hhmm.slice(3, 5));

function bandAt(schedule, hhmm) {
  const m = minutes(hhmm);
  for (const b of schedule) {
    const f = minutes(b.from), t = minutes(b.to);
    if (f < t ? f <= m && m < t : m >= f || m < t) return b;
  }
  throw new Error(`no Salik band for ${hhmm}`);
}

// Toll for one crossing of a Salik gate at a local time "YYYY-MM-DDTHH:MM".
export function salikToll(when, { ramadan = false, holidayOrEvent = false } = {}) {
  const day = when.slice(0, 10);
  const weekday = new Date(`${day}T12:00:00Z`).getUTCDay(); // 0 = Sunday
  const sunday = weekday === 0 && !holidayOrEvent;
  const key = (ramadan ? "ramadan_" : "") + (sunday ? "sunday" : "mon_sat");
  const band = bandAt(rule("salik.toll", day).value[key], when.slice(11, 16));
  let vatRate = 0;
  try { vatRate = rule("salik.vat", day).value; } catch { vatRate = 0; }
  const vat = r2(band.aed * vatRate);
  return { when, schedule: key, band: band.band, toll: band.aed, vat, total: r2(band.aed + vat) };
}

// Read a public parking zone code such as "365N": community number and name, tariff letters, fares.
export function parkingCode(code) {
  const m = CODE.exec(code);
  if (!m) throw new Error(`not a parking zone code: ${code} (expected 3 digits and 1 or 2 letters, like 365C)`);
  const num = Number(m[1]), letters = m[2].toUpperCase();
  const comm = data.tables.dm_communities.find((c) => Number(c.community_no) === num);
  const fares = data.tables.parking_tariffs.filter((t) => t.zone_letters === letters);
  return {
    code: `${num}${letters}`,
    community_no: num,
    name_en: comm ? comm.name_en : null,
    name_ar: comm ? comm.name_ar : null,
    rta_paid_parking_area: (comm && comm.rta_paid_parking_area) || null,
    letters,
    premium: letters.length === 2 && letters.endsWith("P"),
    tariff: fares.length ? fares[0].description : null,
    charging_hours: fares.length ? fares[0].charging_hours : null,
    days: fares.length ? fares[0].days : null,
    fares: fares.map((t) => ({ hours: Number(t.duration_hours), non_peak: Number(t.non_peak_aed), peak: Number(t.peak_aed) })),
  };
}

// Fare for a ticket of the given length in a zone ("AP", "B", or a full code like "365C").
const STANDARD = ["A", "AP", "B", "BP", "C", "CP", "D", "DP"];

// The fare a driver pays on the date `on`: with 5% VAT from 1 June 2026, without it before.
export function parkingFee(zone, hours, { peak = false, on = today() } = {}) {
  const letters = CODE.test(zone) ? parkingCode(zone).letters : zone.toUpperCase();
  const t = data.tables.parking_tariffs.find((x) => x.zone_letters === letters && Number(x.duration_hours) === Number(hours));
  if (!t) throw new Error(`Parkin lists no ${hours}-hour fare for zone ${letters}`);
  const fare = Number(peak ? t.peak_aed : t.non_peak_aed);
  const first = (id) => data.rules.find((r) => r.id === id);
  const vat = first("parkin.vat");
  if (on >= vat.effective_from) return fare;
  if (!STANDARD.includes(letters) || on < first("parkin.premium_peak_hour").effective_from)
    throw new Error(`the fare of zone ${letters} on ${on} is not on record`);
  return r2(fare / (1 + vat.value));
}

// One month of a home's running costs: DEWA electricity and water, sewerage fee, housing fee, Salik.
// salik: local times of gate crossings, or [when, count] pairs. District cooling is not included.
export function monthlyCosts(kwh, waterM3, { annualRent = null, on = today(), salik = [], includeMeterCharges = true, network = "public_network", occupantIsUaeNational = false } = {}) {
  const bill = dewaBill(kwh, waterM3, { on, includeMeterCharges });
  const lines = [
    { item: "electricity (DEWA, with VAT)", amount: bill.electricity.total },
    { item: "water (DEWA, with VAT)", amount: bill.water.total },
    { item: "sewerage fee", amount: sewerageFee(waterM3, { on, network, occupantIsUaeNational }).amount },
  ];
  if (annualRent) lines.push({ item: "housing fee", amount: housingFee(annualRent, { on }).monthly });
  if (salik.length) {
    let total = 0;
    for (const s of salik) {
      const [when, count] = typeof s === "string" ? [s, 1] : s;
      total += salikToll(when).total * count;
    }
    lines.push({ item: "Salik", amount: r2(total) });
  }
  return { on, lines, total: r2(lines.reduce((s, l) => s + l.amount, 0)) };
}

export function fuelSurchargeHistory() {
  return data.tables.dewa_fuel_surcharge;
}
