import { test } from "node:test";
import assert from "node:assert/strict";
import { corsHeaders, parseCallback } from "../src/callback.ts";

test("parseCallback accepts a normal request and cleans the number", () => {
  const r = parseCallback({ phone: "+91 98765 43210", topic: "late_talker", best_time: "evening", page: "/child-not-talking/", consent: "yes", gclid: "Cj0KCQiA_abc-123XYZ" });
  assert.ok(r.ok);
  if (r.ok) assert.deepEqual(r.data, { phone: "919876543210", topic: "late_talker", best_time: "evening", page: "/child-not-talking/", gclid: "Cj0KCQiA_abc-123XYZ", from_ad: 1 });
});

test("parseCallback needs consent and a real Indian mobile", () => {
  assert.equal(parseCallback({ phone: "9876543210" }).ok, false);
  assert.equal(parseCallback({ phone: "12345", consent: "yes" }).ok, false);
  assert.equal(parseCallback({ phone: "5876543210", consent: "yes" }).ok, false);
});

test("parseCallback drops unknown topics, odd pages and bots", () => {
  const r = parseCallback({ phone: "09876543210", topic: "hack", best_time: "x", page: "javascript:alert(1)", consent: "yes" });
  assert.ok(r.ok);
  if (r.ok) { assert.equal(r.data.topic, null); assert.equal(r.data.best_time, "asap"); assert.equal(r.data.page, null); assert.equal(r.data.from_ad, 0); }
  const bot = parseCallback({ phone: "9876543210", consent: "yes", website: "spam.com" });
  assert.equal(bot.ok, false);
  if (!bot.ok) assert.equal(bot.spam, true);
});

test("corsHeaders allows only vocalzz.com", () => {
  assert.equal(corsHeaders("https://vocalzz.com")["Access-Control-Allow-Origin"], "https://vocalzz.com");
  assert.equal(corsHeaders("https://evil.example")["Access-Control-Allow-Origin"], undefined);
});
