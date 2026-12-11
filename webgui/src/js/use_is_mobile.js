import { ref } from "vue";

/**
 * Matches smartphones and tablets in portrait mode. The columns of the desktop
 * layout need about 1000px, so iPads in landscape mode and laptops are excluded.
 */
const portraitQuery = window.matchMedia("(max-width: 1023.98px)");

/**
 * Matches smartphones in landscape mode. The width limit excludes desktop
 * windows that are just very flat, tablets are excluded by the height limit.
 */
const landscapeQuery = window.matchMedia(
    "(orientation: landscape) and (max-height: 500px) and (max-width: 1000px)"
);

/**
 * Whether the mobile layout (portrait or landscape) is active. Shared by all components.
 */
const isMobile = ref(false);

/**
 * Whether the landscape variant of the mobile layout is active.
 */
const isMobileLandscape = ref(false);

function update() {
    isMobileLandscape.value = landscapeQuery.matches;
    isMobile.value = portraitQuery.matches || landscapeQuery.matches;
}

update();
portraitQuery.addEventListener("change", update);
landscapeQuery.addEventListener("change", update);

/**
 * Returns a ref that is true if the screen is small enough for the mobile layout.
 * @returns {Ref<boolean>}
 */
export function useIsMobile() {
    return isMobile;
}

/**
 * Returns a ref that is true if the landscape variant of the mobile layout is active.
 * In that case, useIsMobile() is true as well.
 * @returns {Ref<boolean>}
 */
export function useIsMobileLandscape() {
    return isMobileLandscape;
}
