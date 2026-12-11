<!-- The output field of RISC-V with a heading -->
<script setup>
import OutputField from "../OutputField.vue";

import { useRiscvSimulationStore } from "@/js/riscv_simulation_store";

const simulationStore = useRiscvSimulationStore();
const additionalMessageGetter = () => simulationStore.output;
</script>

<template>
    <div class="wrapper">
        <span class="archsim-text-element-heading">Output</span>
        <OutputField
            class="output"
            :simulation-store="simulationStore"
            :additional-message-getter
            :exit-code="simulationStore.exitCode"
        />
    </div>
</template>

<style scoped>
.wrapper {
    display: flex;
    flex-direction: column;
}

/* use the width of the column (more specific than the rule in OutputField) */
.wrapper .output {
    flex: 1 1 auto;
    overflow-y: auto;
    max-width: none;
}
</style>
