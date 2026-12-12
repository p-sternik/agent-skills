const js = require('@eslint/js');
const globals = require('globals');

module.exports = [
  { ignores: ['.venv/**', '.tools/**'] },
  js.configs.recommended,
  { files: ['**/*.cjs'], languageOptions: { globals: globals.node } },
  {
    files: ['skills/**/*.html'],
    languageOptions: { globals: globals.browser },
    processor: {
      preprocess(source) {
        return [...source.matchAll(/<script>([\s\S]*?)<\/script>/gi)].map(
          (match) => '\n'.repeat(source.slice(0, match.index).split('\n').length - 1) + match[1],
        );
      },
      postprocess(messages) {
        return messages.flat();
      },
    },
  },
];
