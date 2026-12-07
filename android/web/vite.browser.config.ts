import {defineConfig,mergeConfig} from 'vite';
import {fileURLToPath} from 'node:url';
import base from './vite.config';
export default mergeConfig(base,defineConfig({build:{outDir:'browser-dist',emptyOutDir:true,rollupOptions:{input:fileURLToPath(new URL('./browser.html',import.meta.url))}}}));
