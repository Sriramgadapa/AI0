const withTailwind = require('tailwindcss/lib/cjs')

module.exports = withTailwind({
  reactStrictMode: true,
  images: {
    unoptimized: true,
  },
  typescript: {
    tsconfigPath: './tsconfig.json',
  },
})
