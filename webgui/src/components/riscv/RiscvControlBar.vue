<!-- The control buttons (step, run, ...) for RISC-V -->
<script setup>
import { computed } from "vue";
import RiscvElementToggle from "./RiscvElementToggle.vue";
import RiscvControlButtons from "./RiscvControlButtons.vue";
import RiscvVisToggle from "./RiscvVisToggle.vue";
import PerformanceMetrics from "../PerformanceMetrics.vue";
import NavBrand from "../NavBrand.vue";
import { useRiscvSimulationStore } from "@/js/riscv_simulation_store";
import { useIsMobile } from "@/js/use_is_mobile";

const simulationStore = useRiscvSimulationStore();
const isMobile = useIsMobile();

// the metrics and settings icons are right-aligned
const metricsClass = computed(() => (isMobile.value ? "ms-auto me-2" : "me-3"));
// smaller gaps on smartphones
const gapClass = computed(() => (isMobile.value ? "2" : "3"));

let additionalMessageGetter = () => {
    let message = "";
    if (simulationStore.dataCacheStats !== null) {
        const hits = simulationStore.dataCacheStats.hits;
        const misses = simulationStore.dataCacheStats.accesses - hits;
        message += `Data Cache Hits: ${hits}\nData Cache Misses: ${misses}`;
    }
    if (simulationStore.instructionCacheStats !== null) {
        const hits = simulationStore.instructionCacheStats.hits;
        const misses = simulationStore.instructionCacheStats.accesses - hits;
        if (message !== "") {
            message += "\n";
        }
        message += `Instruction Cache Hits: ${hits}\nInstruction Cache Misses: ${misses}`;
    }
    return message;
};
</script>

<template>
    <nav id="nav-bar" class="py-1 px-2">
        <NavBrand :class="'me-' + gapClass" />
        <RiscvControlButtons />
        <RiscvElementToggle v-show="!isMobile" class="ms-3" />
        <RiscvVisToggle v-show="!isMobile" class="ms-auto me-3" />
        <PerformanceMetrics
            :simulation-store="simulationStore"
            :additional-message-getter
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
    align-items: center;
}
</style>
