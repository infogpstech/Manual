module.exports = [
  {
    files: ["assets/js/*.js"],
    languageOptions: {
      ecmaVersion: "latest",
      sourceType: "script",
      globals: {
        window: "readonly",
        document: "readonly",
        CSS: "readonly",
        DOMParser: "readonly",
        Element: "readonly",
        location: "readonly",
        performance: "readonly",
        URL: "readonly",
        requestAnimationFrame: "readonly",
        matchMedia: "readonly",
        history: "readonly",
        AbortController: "readonly",
        fetch: "readonly",
        setTimeout: "readonly",
        clearTimeout: "readonly",
        console: "readonly",
        Node: "readonly",
        HTMLElement: "readonly",
        MutationObserver: "readonly",
        ResizeObserver: "readonly",
        IntersectionObserver: "readonly",
        CustomEvent: "readonly",
        Event: "readonly",
        navigator: "readonly",
        getComputedStyle: "readonly",
        localStorage: "readonly"
      }
    },
    rules: {
      "no-undef": "error",
      "no-unreachable": "error",
      "no-dupe-keys": "error",
      "no-duplicate-case": "error",
      "no-func-assign": "error",
      "no-irregular-whitespace": "error",
      "no-loss-of-precision": "error",
      "no-redeclare": "error",
      "no-sparse-arrays": "error",
      "no-unsafe-finally": "error",
      "valid-typeof": "error"
    }
  }
];
