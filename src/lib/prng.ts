/**
 * This module holds the seeded random generator that drives every simulation on the page. It also
 * holds the seed that the simulations share.
 */

/**
 * Every simulation starts from this seed. The seed is 1871, the year of Jevons's *The Theory of
 * Political Economy*.
 */
export const SEED = 1871;

/**
 * Returns a Mulberry32 generator for `seed`. Mulberry32 is a small seeded generator that returns
 * floats in [0, 1).
 *
 * The generator drives the simulations, so that every visitor and the server render see the same
 * sequence. The generator must not be used for anything secret.
 */
export function mulberry32(seed: number): () => number {
  let state = seed >>> 0;
  return () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Returns an integer in `[min, max]` drawn from `rand`. */
export function randInt(rand: () => number, min: number, max: number): number {
  return min + Math.floor(rand() * (max - min + 1));
}

/**
 * Returns one of `items`, drawn from `rand`.
 * Error cases:
 * - `items` is empty
 */
export function pick<T>(rand: () => number, items: readonly T[]): T {
  const item = items[randInt(rand, 0, items.length - 1)];
  // Only an empty list leaves nothing to pick. Callers pass fixed tables that are not empty.
  if (item === undefined) throw new Error("pick: no items to choose from");
  return item;
}
