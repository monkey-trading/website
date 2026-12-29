/** Tests the exhaustiveness check. */

import { describe, expect, it } from "vitest";

import { unreachable } from "./unreachable";

describe("unreachable", () => {
  it("throws, naming where and the value, if a value outside its type gets there", () => {
    // Only a value that the type system was told is impossible can reach `unreachable`. The test
    // therefore has to declare its value impossible, with `as never`.
    const impossible = { status: "unknown" } as never;
    expect(() => unreachable(impossible, "indexNote")).toThrow('indexNote: unhandled value {"status":"unknown"}');
  });
});
