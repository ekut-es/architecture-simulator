import { fileURLToPath, URL } from "node:url";

import { defineConfig } from "vite";
import vue from "@vitejs/plugin-vue";

// https://vitejs.dev/config/
export default defineConfig({
    plugins: [vue()],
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
