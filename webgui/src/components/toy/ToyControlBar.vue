<!-- The control bar for TOY -->
<script setup>
import { computed } from "vue";
import ToyElementToggle from "./ToyElementToggle.vue";
import ToyControlButtons from "./ToyControlButtons.vue";
import ToyVisToggle from "./ToyVisToggle.vue";
import PerformanceMetrics from "../PerformanceMetrics.vue";
import NavBrand from "../NavBrand.vue";
import { useToySimulationStore } from "@/js/toy_simulation_store";
import { useIsMobile } from "@/js/use_is_mobile";

const simulationStore = useToySimulationStore();
const isMobile = useIsMobile();

// the metrics and settings icons are right-aligned
const metricsClass = computed(() => (isMobile.value ? "ms-auto me-2" : "me-3"));
// smaller gaps on smartphones
const gapClass = computed(() => (isMobile.value ? "2" : "3"));
</script>

<template>
    <nav id="nav-bar" class="py-1 px-2">
        <NavBrand :class="'me-' + gapClass" />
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
        <button
            class="archsim-icon-button help-button"
            :class="'ms-' + gapClass"
            title="help"
            data-bs-toggle="modal"
            data-bs-target="#help-modal"
        >
            <i class="bi bi-question-circle-fill"></i>
        </button>
    </nav>
</template>

<style scoped>
.settings-button,
.help-button,
.performance-metrics {
    font-size: 1.5rem;
    color: white;
}

#nav-bar {
    background-color: var(--main-accent-color);
    color: white;
    display: flex;
    justify-content: space-between;
}
</style>
