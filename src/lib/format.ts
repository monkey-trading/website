/**
 * This module formats numbers without reference to a locale. The server and the browser
 * therefore render the same text.
 */

/**
 * Formats an integer count of `10^-dp` units as a decimal with `dp` places. For example,
 * `(1234567, 2)` gives `12,345.67`.
 */
export function formatFixed(units: number, dp: number): string {
  const sign = units < 0 ? "-" : "";
  const abs = Math.abs(Math.trunc(units));
  const scale = 10 ** dp;
  const whole = groupThousands(Math.trunc(abs / scale));
  return dp === 0 ? `${sign}${whole}` : `${sign}${whole}.${String(abs % scale).padStart(dp, "0")}`;
}

/** Formats an integer amount in cents as `12,345.67`. */
export function formatCents(cents: number): string {
  return formatFixed(cents, 2);
}

/** Formats an integer quantity in thousandths as `0.250`. */
export function formatMilli(milli: number): string {
  return formatFixed(milli, 3);
}

/**
 * Formats an integer with an explicit sign, such as `+1.3` or `-1.3` for `(±13, 1)`. Zero has no
 * sign.
 */
export function formatSigned(units: number, dp: number): string {
  return units > 0 ? `+${formatFixed(units, dp)}` : formatFixed(units, dp);
}

/** Groups a non-negative integer's digits in threes. For example, `1234567` gives `1,234,567`. */
export function groupThousands(n: number): string {
  return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

/** Shortens a `0x…` hex string to its first and last few digits. */
export function shortHex(hex: string, head = 6, tail = 4): string {
  if (hex.length <= 2 + head + tail) return hex;
  return `${hex.slice(0, 2 + head)}…${hex.slice(-tail)}`;
}
