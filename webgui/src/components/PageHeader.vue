<script setup>
import { globalSettings } from "@/js/global_settings";
// favicon.svg recolored to match the header
import logoUrl from "@/img/logo_header.svg";
</script>

<template>
    <header id="header" class="archsim-main-bg px-2">
        <img id="header-logo" :src="logoUrl" alt="OpenArchSim logo" />
        <div id="page-heading" class="h3 mb-0 col-auto">
            OpenArchSim: {{ globalSettings.selectedIsaName }}
        </div>
        <div class="col-auto ms-auto">
            <button
                id="help-button"
                class="archsim-icon-button"
                title="help"
                data-bs-toggle="modal"
                data-bs-target="#help-modal"
            >
                <i class="bi bi-question-circle-fill"></i>
            </button>
        </div>
    </header>
</template>

<style scoped>
#header {
    background-color: var(--main-accent-color);
    color: white;
    display: flex;
    align-items: center;
}

#header-logo {
    height: 2.25rem;
    margin-right: 0.5rem;
}

#help-button {
    color: white;
    font-size: 2rem;
}
</style>
