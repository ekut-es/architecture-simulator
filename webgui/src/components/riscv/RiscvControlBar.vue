<!-- The control buttons (step, run, ...) for RISC-V -->
<script setup>
import { computed } from "vue";
import RiscvElementToggle from "./RiscvElementToggle.vue";
import RiscvControlButtons from "./RiscvControlButtons.vue";
import RiscvVisSelect from "./RiscvVisSelect.vue";
import PerformanceMetrics from "../PerformanceMetrics.vue";
import { useRiscvSimulationStore } from "@/js/riscv_simulation_store";
import { useIsMobile, useIsMobileLandscape } from "@/js/use_is_mobile";

const simulationStore = useRiscvSimulationStore();
const isMobile = useIsMobile();
const isMobileLandscape = useIsMobileLandscape();

// the metrics and settings icons are right-aligned (or at the bottom in landscape mode)
const metricsClass = computed(() => {
    if (isMobileLandscape.value) {
        return "mt-auto mb-2";
    }
    return isMobile.value ? "ms-auto me-3" : "me-3";
});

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
    <nav
        id="nav-bar"
        class="py-1 px-2"
        :class="{ vertical: isMobileLandscape }"
    >
        <RiscvControlButtons />
        <RiscvElementToggle v-show="!isMobile" class="ms-3" />
        <RiscvVisSelect v-show="!isMobile" class="ms-auto me-3" />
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
    align-items: center;
}
/* landscape mode: vertical bar on the left side */
#nav-bar.vertical {
    flex-direction: column;
    justify-content: flex-start;
    align-items: center;
    padding-left: calc(0.5rem + env(safe-area-inset-left, 0px)) !important;
}
</style>
