import { test } from "node:test";
import assert from "node:assert/strict";
import { ortalama } from "./ortalama.js";

test("not ortalaması", () => {
  assert.equal(ortalama([80, 90, 100]), 90);
});

test("boş liste 0 döner", () => {
  assert.equal(ortalama([]), 0);
});
