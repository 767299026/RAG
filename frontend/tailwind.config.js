/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: '#7c3aed',
        'primary-light': '#a78bfa',
        'primary-dark': '#5b21b6',
        accent: '#06b6d4',
        'accent-pink': '#ec4899',
        surface: '#ffffff',
        bg: '#f0f0f8',
        'bg-soft': '#e8e8f4',
        text: '#1e1b4b',
        'text-muted': '#6b7280',
        'text-light': '#9ca3af',
      },
      fontFamily: {
        sans: ['"Noto Sans SC"', '-apple-system', 'BlinkMacSystemFont', 'sans-serif'],
      },
      borderRadius: {
        '2xl': '16px',
        '3xl': '24px',
      },
      boxShadow: {
        'card': '0 2px 12px rgba(0,0,0,0.04)',
        'card-hover': '0 8px 30px rgba(124,58,237,0.12)',
        'btn': '0 4px 15px rgba(124,58,237,0.25)',
        'btn-hover': '0 6px 25px rgba(124,58,237,0.4)',
      }
    },
  },
  plugins: [],
}
