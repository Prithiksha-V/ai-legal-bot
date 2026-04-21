import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/chat': 'http://localhost:5000',
      '/get-news': 'http://localhost:5000',
      '/tracked': 'http://localhost:5000',
      '/track': 'http://localhost:5000',
      '/untrack': 'http://localhost:5000'
    }
  }
})
