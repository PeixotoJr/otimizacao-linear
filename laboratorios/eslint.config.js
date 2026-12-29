// ESLint (flat config) dos laboratórios: recomendações do ESLint + estilo do projeto.
import js from "@eslint/js";
import globals from "globals";

export default [
  { ignores: ["assets/vendor/**", "node_modules/**"] },
  js.configs.recommended,
  {
    files: ["**/*.js"],
    languageOptions: {
      ecmaVersion: 2023,
      sourceType: "module",
      globals: { ...globals.browser },
    },
    rules: {
      "no-unused-vars": ["error", { argsIgnorePattern: "^_" }],
      "prefer-const": "error",
      "no-var": "error",
      eqeqeq: ["error", "always"],
    },
  },
  {
    files: ["testes/**/*.js", "eslint.config.js"],
    languageOptions: { globals: { ...globals.node } },
  },
];
