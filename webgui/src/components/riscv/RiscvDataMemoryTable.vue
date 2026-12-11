<!-- A table that holds the data memory for RISC-V -->
<script setup>
import { computed } from "vue";

import { useRiscvSimulationStore } from "@/js/riscv_simulation_store";
import { riscvSettings } from "@/js/riscv_settings";
import { valuesTooltipText } from "@/js/util";

const simulationStore = useRiscvSimulationStore();

// An array that we can nicely iterate over in the template
const dataMemoryEntries = computed(() => {
    const result = [];
    for (const entry of simulationStore.dataMemoryEntries) {
        result.push({
            hexAdress: entry[0][1],
            value: entry[1][riscvSettings.memoryRepresentation.value],
            values: entry[1],
            doHighlight: simulationStore.hasStarted && entry[2],
        });
    }
    return result;
});
</script>

<template>
    <div class="wrapper">
        <span class="archsim-text-element-heading">Data Memory</span>
        <div class="table-wrapper">
            <table
                class="table table-sm table-hover table-bordered archsim-mono-table mb-0"
            >
                <thead>
                    <tr>
                        <th style="min-width: 9.5em">Address</th>
                        <th style="min-width: 10em">Value</th>
                    </tr>
                </thead>
                <tbody id="riscv-data-memory-table-body">
                    <tr v-for="entry of dataMemoryEntries">
                        <td>{{ entry.hexAdress }}</td>
                        <td
                            :title="valuesTooltipText(entry)"
                            :class="[
                                { highlight: entry.doHighlight },
                                'text-end',
                            ]"
                        >
                            {{ entry.value }}
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
</template>

<style scoped>
.wrapper {
    display: flex;
    flex-direction: column;
}

.table-wrapper {
    overflow-y: auto;
}

.highlight {
    background-color: var(--highlight-color) !important;
}

#riscv-data-memory-table-body > tr > td:nth-child(1) {
    text-align: right;
}
</style>
