/**
 * This module models the MONKEY allocation schedule in normalized form. The model comes from the
 * canonical proposal for allocating MONKEY every ten minutes.
 */

// The schedule counts half-years of equal length. The schedule is a mathematical ceiling. It is
// neither the final calendar nor the minted supply.
export const SCHEDULE_HALF_YEARS = [0, 1, 2, 3, 4] as const;

/**
 * Returns the cumulative scheduled allocation after `halfYears` full half-years, in basis points of
 * the original maximum supply.
 */
export function scheduledAllocationBps(halfYears: number): number {
  return Math.trunc(10_000 * (1 - 2 ** -halfYears));
}
