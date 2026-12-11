<!-- The toggle button group for toggling the riscv elements. -->
<script setup>
import ToggleButton from "../ToggleButton.vue";

import { riscvSettings } from "@/js/riscv_settings";
</script>

<template>
    <div
        class="btn-group"
        role="group"
        aria-label="Toggle visibility of the columns on the left side"
    >
        <ToggleButton
            v-model="riscvSettings.showInput.value"
            base-id="riscv-toggle-input"
            title="Code"
            >Code</ToggleButton
        >
        <ToggleButton
            v-model="riscvSettings.showProgram.value"
            base-id="riscv-toggle-program"
            title="Instruction memory and output"
            >Instructions/Output</ToggleButton
        >
        <ToggleButton
            v-model="riscvSettings.showState.value"
            base-id="riscv-toggle-state"
            title="Registers and data memory"
            >Registers/Data</ToggleButton
        >
    </div>
</template>
