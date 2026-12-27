const assert = require("node:assert/strict");
const { measures } = require("./app");
let n = 0;
for (const items of Object.values(measures)) {
  for (const [name, , , fields, calculate, chart] of items) {
    const defaults = fields.map(f => f.value);
    for (const result of calculate(defaults)) assert(Number.isFinite(result.value), name);
    if (chart) assert(chart(defaults).points.every(p => p.every(Number.isFinite)), name);
    n++;
  }
}
assert(Math.abs(measures.Thermodynamics[0][4]([8,1.4])[0].value - 44.7955243) < 1e-5);
assert.equal(measures.Mechanics[0][4]([1000,100])[0].value,10);
assert.equal(measures["Data & units"][2][4]([32,"F","C"])[0].value,0);
console.log(n + " calculator default scenarios passed.");
