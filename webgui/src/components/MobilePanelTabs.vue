<!-- Tab bar at the bottom of the screen for selecting the displayed panel in the mobile layout. -->
<script setup>
// favicon.svg recolored to match the header
import logoUrl from "@/img/logo_header.svg";

/**
 * The key of the currently selected tab.
 */
const activeTab = defineModel();
/**
 * tabs: Array of {key, label, icon} objects, icon being a bootstrap icon name.
 * vertical: Whether to show the tabs as a column on the right side (landscape mode).
 */
const props = defineProps({ tabs: Array, vertical: Boolean });
</script>

<template>
    <nav
        class="mobile-tabs"
        :class="{ vertical }"
        aria-label="Select the displayed element"
    >
        <!-- the header is hidden in landscape mode, so logo and help are shown here -->
        <img
            v-if="vertical"
            class="logo"
            :src="logoUrl"
            alt="OpenArchSim logo"
        />
        <button
            v-for="tab in tabs"
            :key="tab.key"
            class="mobile-tab"
            :class="{ active: activeTab === tab.key }"
            :aria-pressed="activeTab === tab.key"
            @click="activeTab = tab.key"
        >
            <i class="bi" :class="tab.icon"></i>
            <span class="label">{{ tab.label }}</span>
        </button>
        <button
            v-if="vertical"
            class="archsim-icon-button help-button"
            title="help"
            data-bs-toggle="modal"
            data-bs-target="#help-modal"
        >
            <i class="bi bi-question-circle-fill"></i>
        </button>
    </nav>
</template>

<style scoped>
.mobile-tabs {
    display: flex;
    background-color: var(--bs-secondary-bg);
    border-top: 1px solid var(--bs-border-color);
    padding-bottom: env(safe-area-inset-bottom, 0px);
}

.mobile-tab {
    flex: 1 1 0;
    min-width: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 0.3em 0.1em;
    border: none;
    background: transparent;
    color: var(--bs-secondary-color);
    font-size: 0.75rem;
}

.mobile-tab .bi {
    font-size: 1.3rem;
    line-height: 1.2;
}

.mobile-tab .label {
    max-width: 100%;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}

.mobile-tab.active {
    color: var(--main-accent-color);
    font-weight: bold;
    box-shadow: inset 0 3px 0 var(--main-accent-color);
}

/* landscape mode: column on the right side */
.mobile-tabs.vertical {
    flex-direction: column;
    width: 4.5rem;
    border-top: none;
    border-left: 1px solid var(--bs-border-color);
    padding-bottom: 0;
    padding-right: env(safe-area-inset-right, 0px);
}

.vertical .mobile-tab {
    flex: 1 1 0;
    min-height: 0;
    max-height: 4.5rem;
    justify-content: center;
}

.vertical .mobile-tab.active {
    box-shadow: inset 3px 0 0 var(--main-accent-color);
}

.logo {
    height: 2rem;
    margin: 0.4rem auto;
    padding: 0.2rem;
    border-radius: 0.3rem;
    background-color: var(--main-accent-color);
}

.help-button {
    margin-top: auto;
    padding: 0.4rem 0;
    color: var(--main-accent-color);
    font-size: 1.5rem;
}
</style>
