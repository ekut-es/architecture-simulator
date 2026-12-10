<!-- The toggle button group for toggling the riscv elements. -->
<script setup>
import ToggleButton from "../ToggleButton.vue";

import { riscvSettings } from "@/js/riscv_settings";
</script>

<template>
    <div
        class="btn-group"
        role="group"
        aria-label="Toggle visibility of display elements on the left side"
    >
        <ToggleButton
            v-model="riscvSettings.showInput.value"
            base-id="riscv-toggle-input"
            icon="bi-code-slash"
            title="Input"
            >Input</ToggleButton
        >
        <ToggleButton
            v-model="riscvSettings.showMemory.value"
            base-id="riscv-toggle-memory"
            icon="bi-memory"
            title="Memory"
            >Memory</ToggleButton
        >
        <ToggleButton
            v-model="riscvSettings.showRegistersOutput.value"
            base-id="riscv-toggle-registers-output"
            icon="bi-list-ol"
            title="Registers/Output"
            >Registers/Output
        </ToggleButton>
    </div>
</template>
