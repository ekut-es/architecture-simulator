<!-- The register table of RISC-V with a heading -->
<script setup>
import RiscvRegisterTable from "./RiscvRegisterTable.vue";
</script>

<template>
    <div class="wrapper">
        <span class="archsim-text-element-heading">Registers</span>
        <RiscvRegisterTable class="registers" />
    </div>
</template>

<style scoped>
.wrapper {
    display: flex;
    flex-direction: column;
}

.registers {
    overflow-y: auto;
}
</style>
