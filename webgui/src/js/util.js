import { ref, onUnmounted } from "vue";

/**
 * Returns a ref that will contain a blob URL of the file at path.
 * Requests of <object> elements are not handled by the service worker, so
 * their data has to be fetched like this to be available offline.
 * Must be called during the setup of a component.
 * @param {string} path The path to the file.
 * @returns {Ref<string|null>} The blob URL, null until the file is fetched.
 */
export function useObjectUrl(path) {
    const objectUrl = ref(null);
    // the component may be unmounted before the fetch is done
    let unmounted = false;
    fetch(path)
        .then((response) => {
            if (!response.ok) {
                throw new Error(`Failed to fetch ${path}: ${response.status}`);
            }
            return response.blob();
        })
        .then((blob) => {
            if (!unmounted) {
                objectUrl.value = URL.createObjectURL(blob);
            }
        })
        .catch((error) => console.error(error));
    onUnmounted(() => {
        unmounted = true;
        if (objectUrl.value !== null) {
            URL.revokeObjectURL(objectUrl.value);
        }
    });
    return objectUrl;
}

export function valuesTooltipText(entry) {
    let values = "";
    values += "binary: " + entry.values[0] + "\n";
    values += "unsigned decimal: " + entry.values[1] + "\n";
    values += "signed decimal: " + entry.values[3] + "\n";
    values += "hexadecimal: " + entry.values[2];
    return values;
}
