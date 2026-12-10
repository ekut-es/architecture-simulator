import { fileURLToPath, URL } from "node:url";

import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";
import { VitePWA } from "vite-plugin-pwa";
import { minimal2023Preset } from "@vite-pwa/assets-generator/config";
import { viteStaticCopy } from "vite-plugin-static-copy";

const pyodideDir = fileURLToPath(
    new URL("../node_modules/pyodide", import.meta.url)
);

// https://vitejs.dev/config/
export default defineConfig({
    plugins: [
        vue(),
        // serve the pyodide runtime ourselves, so that the app does not need
        // any CDN and can be used offline (the python packages are bundled
        // as assets, see load_pyodide.js)
        viteStaticCopy({
            targets: [
                {
                    src: [
                        "pyodide.asm.mjs",
                        "pyodide.asm.wasm",
                        "python_stdlib.zip",
                        "pyodide-lock.json",
                    ].map((file) => `${pyodideDir}/${file}`),
                    dest: "pyodide",
                    rename: { stripBase: true },
                },
            ],
        }),
        VitePWA({
            registerType: "autoUpdate",
            pwaAssets: {
                image: "public/openarchsim.svg",
                // the logo is too detailed for a favicon, public/favicon.svg
                // and public/favicon.ico are used instead (see index.html)
                preset: {
                    ...minimal2023Preset,
                    transparent: {
                        ...minimal2023Preset.transparent,
                        favicons: [],
                    },
                },
                includeHtmlHeadLinks: false,
            },
            manifest: {
                name: "Open Architecture Simulator",
                short_name: "OpenArchSim",
                description:
                    "Simulator for the RISC-V and Toy architectures, running in the browser",
                theme_color: "#ffffff",
                background_color: "#ffffff",
                display: "standalone",
            },
            workbox: {
                globPatterns: [
                    "**/*.{js,mjs,css,html,svg,png,ico,woff2,wasm,zip,json,whl}",
                ],
                // old archsim wheels in public/ are not needed by the app
                globIgnores: ["*.whl"],
                // pyodide.asm.wasm is about 10 MB
                maximumFileSizeToCacheInBytes: 20 * 1024 * 1024,
                // bootstrap-icons requests its fonts with a hash as query
                ignoreURLParametersMatching: [/.*/],
            },
        }),
    ],
    resolve: {
        alias: {
            "@": fileURLToPath(new URL("./src", import.meta.url)),
        },
    },
    assetsInclude: ["**/*.whl"],
    css: {
        preprocessorOptions: {
            scss: {
                // Bootstrap's SCSS still uses deprecated Sass features
                quietDeps: true,
            },
        },
    },
    build: {
        rollupOptions: {
            output: {
                assetFileNames() {
                    return "assets/[hash]/[name][extname]";
                },
            },
        },
    },
});
