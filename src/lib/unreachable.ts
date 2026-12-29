/** This module holds the exhaustiveness check that ends every `switch` over a union. */

/**
 * Marks a `switch` as exhaustive. The type checker rejects the call while any member of the union
 * is unhandled.
 * Error cases:
 * - the call is reached at run time, which only a value outside its declared type can do
 */
export function unreachable(value: never, where: string): never {
  throw new Error(`${where}: unhandled value ${JSON.stringify(value)}`);
}
