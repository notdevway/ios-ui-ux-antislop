import test from "node:test";
import assert from "node:assert/strict";
import { staggerDelays, typewriterPrefix, scramble, countUp, easeOutCubic, exitDuration, looksLikeEmail } from "./reference/algorithms.mjs";

const seeded = (seed) => () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 2 ** 32);

test("stagger: total spread never exceeds the cap, first item is immediate", () => {
  for (const n of [1, 2, 5, 12, 40]) {
    const d = staggerDelays(n, 0.04, 0.6);
    assert.equal(d.length, n);
    assert.equal(d[0], 0);
    assert.ok(d[n - 1] <= 0.6 + 1e-9, `n=${n} last=${d[n - 1]}`);
    for (let i = 1; i < n; i++) assert.ok(d[i] >= d[i - 1]);
  }
  assert.deepEqual(staggerDelays(0, 0.04, 0.6), []);
});

test("typewriter: never splits a grapheme, ends on full text", () => {
  const s = "Café 👨‍👩‍👧 e\u0301!";
  const graphemes = [...new Intl.Segmenter(undefined, { granularity: "grapheme" }).segment(s)].map((x) => x.segment);
  for (let i = 0; i <= 100; i++) {
    const out = typewriterPrefix(s, i / 100);
    assert.ok(graphemes.join("").startsWith(out));
    const outG = [...new Intl.Segmenter(undefined, { granularity: "grapheme" }).segment(out)].length;
    assert.ok(graphemes.slice(0, outG).join("") === out, "prefix must end on a grapheme boundary");
  }
  assert.equal(typewriterPrefix(s, 1), s);
  assert.equal(typewriterPrefix(s, 0), "");
  assert.equal(typewriterPrefix(s, 5), s);   // clamped
  assert.equal(typewriterPrefix(s, -3), ""); // clamped
});

test("scramble: constant length, preserves whitespace, monotonic reveal, exact at t=1", () => {
  const target = "Order confirmed 42";
  const len = [...target].length;
  let prevFinalPrefix = 0;
  for (let i = 0; i <= 20; i++) {
    const t = i / 20;
    const out = scramble(target, t, seeded(7));
    assert.equal([...out].length, len);
    [...target].forEach((c, k) => { if (/\s/.test(c)) assert.equal([...out][k], c); });
    const revealed = Math.floor(t * len);
    assert.equal([...out].slice(0, revealed).join(""), [...target].slice(0, revealed).join(""));
    assert.ok(revealed >= prevFinalPrefix); prevFinalPrefix = revealed;
  }
  assert.equal(scramble(target, 1, seeded(1)), target);
});

test("count-up: starts at from, ends exactly at to, monotonic both directions", () => {
  for (const [a, b] of [[0, 1280], [500, 20], [3.5, 3.5]]) {
    assert.equal(countUp(a, b, 0), a);
    assert.equal(countUp(a, b, 1), b);
    assert.equal(countUp(a, b, 2), b);
    let prev = a;
    for (let i = 1; i <= 50; i++) {
      const v = countUp(a, b, i / 50);
      if (b >= a) assert.ok(v >= prev - 1e-9); else assert.ok(v <= prev + 1e-9);
      prev = v;
    }
  }
  assert.equal(easeOutCubic(0), 0);
  assert.equal(easeOutCubic(1), 1);
});

test("exit is faster than enter", () => {
  for (const enter of [0.18, 0.3, 0.45, 0.5]) assert.ok(exitDuration(enter) < enter);
});

test("email: loose client check fixtures", () => {
  const good = ["a@b.co", "  user.name+tag@example.com ", "x@sub.domain.org"];
  const bad = ["", "   ", "plain", "a@", "@b.co", "a@b", "a@@b.co", "a b@c.co", "a@b..co", "a@.co", "a@b.", "a@b@c.co", "a".repeat(250) + "@b.co"];
  good.forEach((e) => assert.equal(looksLikeEmail(e), true, e));
  bad.forEach((e) => assert.equal(looksLikeEmail(e), false, e));
});
