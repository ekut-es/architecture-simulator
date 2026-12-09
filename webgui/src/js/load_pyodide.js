import { loadPyodide } from "pyodide";

export let pyodide = null;

// the pyodide runtime is served by the app itself, see vite.config.js
const pyodideUrl = new URL(
    `${import.meta.env.BASE_URL}pyodide/`,
    window.location.href
).href;

// archsim and its dependencies, collected by build.sh
const wheelUrls = Object.values(
    import.meta.glob("../../../dist/pyodide-packages/*.whl", {
        query: "?url",
        import: "default",
        eager: true,
    })
).map((url) => new URL(url, window.location.href).href);

/**
 * Loads the pyodide runtime. Installs archsim and its dependencies.
 * Does the necessary python imports. Returns the pyodide Interface.
 *
 * @returns {PyodideInterface} The loaded pyodide interface.
 */
export async function initializePyodide() {
    if (wheelUrls.length === 0) {
        throw new Error(
            "No python packages found in dist/pyodide-packages, run build.sh first."
        );
    }
    pyodide = await loadPyodide({
        indexURL: pyodideUrl,
    });
    await pyodide.loadPackage(wheelUrls);
    await pyodide.runPython(`
from architecture_simulator.gui.webgui import *
`);
    return pyodide;
}
