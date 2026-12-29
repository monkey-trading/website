import js from "@eslint/js";
import { defineConfig, globalIgnores } from "eslint/config";
import jsxA11y from "eslint-plugin-jsx-a11y";
import reactHooks from "eslint-plugin-react-hooks";
import tseslint from "typescript-eslint";

export default defineConfig([
  globalIgnores([".next/**", "out/**", "coverage/**", "next-env.d.ts", "agents/.processes/**"]),
  js.configs.recommended,
  tseslint.configs.recommended,
  reactHooks.configs.flat.recommended,
  jsxA11y.flatConfigs.strict,
  {
    rules: {
      // Every source file, including tests, stays at or under 300 lines. Split a long file rather than
      // exempting it.
      "max-lines": ["error", 300],
      // Narrow the type instead of asserting that a value is not null. An absence that the site's own
      // code cannot produce throws an `Error`.
      "@typescript-eslint/no-non-null-assertion": "error",
      // This rule is set as the strict preset sets it, except that an element with the `log` role may
      // take focus. The keyboard can then scroll a scrolling log in browsers that do not make scroll
      // containers focusable. This follows WCAG 2.1.1.
      "jsx-a11y/no-noninteractive-tabindex": ["error", { tags: [], roles: ["log"], allowExpressionValues: false }],
    },
  },
]);
