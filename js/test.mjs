// Runs tests/vectors.json against the JavaScript library: node --test js/
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import * as hrc from "./index.js";

const vectors = JSON.parse(readFileSync(new URL("../tests/vectors.json", import.meta.url), "utf8"));
const camel = (s) => s.replace(/_([a-z])/g, (_, c) => c.toUpperCase());
const pick = (obj, path) => path.split(".").reduce((o, k) => o[k], obj);

for (const [i, c] of vectors.cases.entries()) {
  test(`${i} ${c.fn}(${JSON.stringify(c.args)}) ${JSON.stringify(c.kwargs)}`, () => {
    const opts = {};
    for (const [k, v] of Object.entries(c.kwargs)) opts[camel(k)] = v;
    const got = hrc[camel(c.fn)](...c.args, opts);
    if (c.expect !== null && typeof c.expect === "object") {
      for (const [k, v] of Object.entries(c.expect)) assert.equal(pick(got, k), v, `${k}: ${c.why}`);
    } else {
      assert.equal(got, c.expect, c.why);
    }
  });
}

test("bill lines add up", () => {
  const b = hrc.dewaBill(4500, 60, { on: "2026-12-13", includeMeterCharges: true });
  for (const s of [b.electricity, b.water]) assert.equal(hrc.r2(s.lines.reduce((t, l) => t + l.amount, 0)), s.subtotal);
});

test("rule versions", () => {
  assert.equal(hrc.rule("dewa.water_slabs", "2025-02-28").measure, "imperial_gallon");
  assert.equal(hrc.rule("dewa.water_slabs", "2025-03-01").measure, "m3");
  assert.throws(() => hrc.rule("salik.vat", "2026-05-31"));
  assert.throws(() => hrc.parkingCode("ABC"));
  assert.throws(() => hrc.parkingFee("B", 7.5));
  assert.throws(() => hrc.parkingFee("A", 1, { on: "2025-04-03" }));
  assert.throws(() => hrc.parkingFee("Q", 1, { on: "2026-05-30" }));
});

test("fuel surcharge history has a row a month with an archived copy", () => {
  const rows = hrc.fuelSurchargeHistory();
  assert.ok(rows.length >= 40);
  for (const r of rows) assert.match(r.source_archived_copy, /^https:\/\/web\.archive\.org\/web\/\d{14}\//);
});
