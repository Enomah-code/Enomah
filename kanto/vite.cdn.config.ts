// Build « léger » pour un envoi direct à Vercel : React et abcjs sont chargés depuis esm.sh.
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

const CDN = {
  react: 'https://esm.sh/react@19.3.1',
  'react/jsx-runtime': 'https://esm.sh/react@19.3.1/jsx-runtime',
  'react-dom': 'https://esm.sh/react-dom@19.3.1',
  'react-dom/client': 'https://esm.sh/react-dom@19.3.1/client',
  abcjs: 'https://esm.sh/abcjs@6.7.3',
}

export default defineConfig({
  plugins: [
    react(),
    {
      name: 'import-map',
      transformIndexHtml: (html) =>
        html.replace('<head>', `<head>\n    <script type="importmap">${JSON.stringify({ imports: CDN })}</script>`),
    },
  ],
  base: './',
  build: { outDir: 'dist-cdn', rolldownOptions: { external: Object.keys(CDN) } },
})
