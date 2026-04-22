/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: 'class',
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "#02040a",
        foreground: "#f8fafc",
        card: "rgba(10, 10, 15, 0.7)",
        primary: {
          DEFAULT: "#2563eb",
          hover: "#1d4ed8",
        },
        risk: {
          critical: "#7e22ce",
          high: "#dc2626",
          medium: "#ca8a04",
          low: "#16a34a",
          info: "#3b82f6",
        }
      },
      borderRadius: {
        '3xl': '2rem',
      },
      backgroundImage: {
        "gradient-radial": "radial-gradient(var(--tw-gradient-stops))",
        "gradient-conic": "conic-gradient(from 180deg at 50% 50%, var(--tw-gradient-stops))",
      },
    },
  },
  plugins: [],
};
