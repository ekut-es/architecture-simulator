import { loadPyodide, version as pyodideVersion } from "pyodide";

export let pyodide = null;

/**
 * Loads the pyodide runtime. Installs micropip and archsim.
 * Does the necessary python imports. Returns the pyodide Interface.
 *
 * @returns {PyodideInterface} The loaded pyodide interface.
 */
export async function initializePyodide(architectureSimulatorPackageUrl) {
    pyodide = await loadPyodide({
        indexURL: `https://cdn.jsdelivr.net/pyodide/v${pyodideVersion}/full/`,
    });
    await pyodide.loadPackage("micropip");
    const micropip = pyodide.pyimport("micropip");
    await micropip.install(architectureSimulatorPackageUrl);
    await pyodide.runPython(`
from architecture_simulator.gui.webgui import *
`);
    return pyodide;
}
