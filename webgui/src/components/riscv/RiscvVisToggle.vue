<!-- The toggle button group for selecting the riscv visualization on the right side. -->
<script setup>
import { computed, watch } from "vue";
import ToggleButton from "../ToggleButton.vue";
import { riscvSettings } from "@/js/riscv_settings";

/**
 * Returns a writable computed that is true if the given visualization is selected.
 * Selecting it deselects the others, deselecting it hides the visualization.
 * @param {string} name Name of the visualization, as used in visContainerSelection.
 */
function selectionModel(name) {
    return computed({
        get: () => riscvSettings.visContainerSelection.value === name,
        set: (selected) => {
            riscvSettings.visContainerSelection.value = selected
                ? name
                : "None";
        },
    });
}

const showProcessor = selectionModel("Processor");
const showDataCache = selectionModel("Data Cache");
const showInstructionCache = selectionModel("Instruction Cache");

// Select the processor view if the user disables the cache he is currently viewing.
watch(
    () => [
        riscvSettings.dataCache.value.enable,
        riscvSettings.instructionCache.value.enable,
        riscvSettings.dataCacheTooBig.value,
        riscvSettings.instructionCacheTooBig.value,
    ],
    ([
        enableDataCache,
        enableInstructionCache,
        dataCacheTooBig,
        instructionCacheTooBig,
    ]) => {
        const selected = riscvSettings.visContainerSelection.value;
        if (
            ((!enableDataCache || dataCacheTooBig) &&
                selected === "Data Cache") ||
            ((!enableInstructionCache || instructionCacheTooBig) &&
                selected === "Instruction Cache")
        ) {
            riscvSettings.visContainerSelection.value = "Processor";
        }
    }
);
</script>

<template>
    <div
        class="btn-group"
        role="group"
        aria-label="Select the element to be displayed on the right side"
    >
        <ToggleButton
            v-model="showProcessor"
            base-id="riscv-toggle-vis-processor"
            icon="bi-cpu"
            title="Processor"
            >Processor</ToggleButton
        >
        <ToggleButton
            v-if="
                riscvSettings.dataCache.value.enable &&
                !riscvSettings.dataCacheTooBig.value
            "
            v-model="showDataCache"
            base-id="riscv-toggle-vis-data-cache"
            icon="bi-database"
            title="Data Cache"
            >D-Cache</ToggleButton
        >
        <ToggleButton
            v-if="
                riscvSettings.instructionCache.value.enable &&
                !riscvSettings.instructionCacheTooBig.value
            "
            v-model="showInstructionCache"
            base-id="riscv-toggle-vis-instruction-cache"
            icon="bi-journal-code"
            title="Instruction Cache"
            >I-Cache</ToggleButton
        >
    </div>
</template>
