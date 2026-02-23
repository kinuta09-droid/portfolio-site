import { defineConfig } from 'astro/config';
import tailwindcore from '@tailwindcss/vite';

// GitHub Pages用のデプロイ設定
// ※ 'site' のURLは、実際のGitHubユーザー名に合わせて修正してください
export default defineConfig({
  site: 'https://kinuta09-droid.github.io',
  base: '/portfolio-site',
  output: 'static',
  vite: {
    plugins: [tailwindcore()],
  },
});