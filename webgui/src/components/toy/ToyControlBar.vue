<!-- The control bar for TOY -->
<script setup>
import { computed } from "vue";
import ToyElementToggle from "./ToyElementToggle.vue";
import ToyControlButtons from "./ToyControlButtons.vue";
import ToyVisToggle from "./ToyVisToggle.vue";
import PerformanceMetrics from "../PerformanceMetrics.vue";
import { useToySimulationStore } from "@/js/toy_simulation_store";
import { useIsMobile, useIsMobileLandscape } from "@/js/use_is_mobile";

const simulationStore = useToySimulationStore();
const isMobile = useIsMobile();
const isMobileLandscape = useIsMobileLandscape();

// the metrics and settings icons are right-aligned (or at the bottom in landscape mode)
const metricsClass = computed(() => {
    if (isMobileLandscape.value) {
        return "mt-auto mb-2";
    }
    return isMobile.value ? "ms-auto me-3" : "me-3";
});
</script>

<template>
    <nav
        id="nav-bar"
        class="py-1 px-2"
        :class="{ vertical: isMobileLandscape }"
    >
        <ToyControlButtons />
        <ToyElementToggle v-show="!isMobile" class="ms-3" />
        <ToyVisToggle v-show="!isMobile" class="ms-auto me-3" />
        <PerformanceMetrics
            :simulation-store
            class="performance-metrics"
            :class="metricsClass"
        />
        <button
            class="archsim-icon-button settings-button"
            title="settings"
            data-bs-toggle="modal"
            data-bs-target="#settings-modal"
        >
            <i class="bi bi-gear-fill"></i>
        </button>
    </nav>
</template>

<style scoped>
.settings-button,
.performance-metrics {
    font-size: 1.5rem;
}

#nav-bar {
    background-color: var(--bs-secondary-bg);
    display: flex;
    justify-content: space-between;
}
/* landscape mode: vertical bar on the left side */
#nav-bar.vertical {
    flex-direction: column;
    justify-content: flex-start;
    align-items: center;
    padding-left: calc(0.5rem + env(safe-area-inset-left, 0px)) !important;
}
</style>
