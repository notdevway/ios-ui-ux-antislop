// Reference implementations of the deterministic parts of the animation and form rules.
// The Swift snippets in the skill port these. Tested by tests/algorithms.test.mjs.

export const clamp01 = (t) => Math.min(1, Math.max(0, t));

/** Stagger delays: constant step, but the total spread is capped. */
export function staggerDelays(count, step, maxSpread) {
  if (count <= 1) return count === 1 ? [0] : [];
  const effective = Math.min(step, maxSpread / (count - 1));
  return Array.from({ length: count }, (_, i) => i * effective);
}

/** Grapheme-safe typewriter: number of user-perceived characters visible at progress t. */
export function typewriterPrefix(text, t) {
  const seg = [...new Intl.Segmenter(undefined, { granularity: "grapheme" }).segment(text)].map((s) => s.segment);
  return seg.slice(0, Math.floor(clamp01(t) * seg.length)).join("");
}

/** Scramble decode: left part final, right part random glyphs, spaces and punctuation-free layout preserved. */
export function scramble(target, t, rng, charset = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") {
  const chars = [...new Intl.Segmenter(undefined, { granularity: "grapheme" }).segment(target)].map((s) => s.segment);
  const revealed = t >= 1 ? chars.length : Math.floor(clamp01(t) * chars.length);
  return chars
    .map((c, i) => (i < revealed || /\s/.test(c) ? c : charset[Math.floor(rng() * charset.length)]))
    .join("");
}

export const easeOutCubic = (t) => 1 - Math.pow(1 - clamp01(t), 3);

/** Count-up value at time t (0..1). Ends exactly on `to`. */
export function countUp(from, to, t, easing = easeOutCubic) {
  if (t >= 1) return to;
  return from + (to - from) * easing(t);
}

/** Exit durations are shorter than entrance durations. */
export const exitDuration = (enter) => Math.round(enter * 0.7 * 1000) / 1000;

/** Loose client-side email check. The server is the authority. */
export function looksLikeEmail(raw) {
  const s = raw.trim();
  if (s.length === 0 || s.length > 254 || /\s/.test(s)) return false;
  const at = s.indexOf("@");
  if (at <= 0 || at !== s.lastIndexOf("@")) return false;
  const domain = s.slice(at + 1);
  return domain.includes(".") && !domain.startsWith(".") && !domain.endsWith(".") && !domain.includes("..");
}
