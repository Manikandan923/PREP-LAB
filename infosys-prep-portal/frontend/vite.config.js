import { defineConfig } from 'vite'; import vue from '@vitejs/plugin-vue'; import { VitePWA } from 'vite-plugin-pwa';
const apiProxy = {
	'/api': { target: process.env.VITE_API_PROXY_TARGET || 'http://localhost:8000', changeOrigin: true },
	'/uploads': { target: process.env.VITE_API_PROXY_TARGET || 'http://localhost:8000', changeOrigin: true },
};

export default defineConfig({
	plugins:[vue(), VitePWA({
		registerType: 'autoUpdate',
		manifest: {
			name: 'PrepPath | Interview Preparation',
			short_name: 'PrepPath',
			description: 'Learn, practice, and prepare for your next interview.',
			start_url: '/',
			scope: '/',
			display: 'standalone',
			background_color: '#101229',
			theme_color: '#171a35',
			icons: [
				{ src: '/preppath-icon-192.png', sizes: '192x192', type: 'image/png' },
				{ src: '/preppath-icon-512.png', sizes: '512x512', type: 'image/png' },
				{ src: '/preppath-icon-512-maskable.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
			],
		},
		workbox: {
			navigateFallbackDenylist: [/^\/api(?:\/|$)/, /^\/uploads(?:\/|$)/],
		},
	})],
	server:{
		host:'0.0.0.0',
		proxy: apiProxy,
	},
	preview: {
		proxy: apiProxy,
	},
});
