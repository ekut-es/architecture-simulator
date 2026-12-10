<script setup>
import { globalSettings } from "@/js/global_settings";
import { useIsMobile } from "@/js/use_is_mobile";
// favicon.svg recolored to match the header
import logoUrl from "@/img/logo_header.svg";

const isMobile = useIsMobile();
</script>

<template>
    <header
        id="header"
        class="archsim-main-bg px-2"
        :class="{ mobile: isMobile }"
    >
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

.mobile #page-heading {
    font-size: 1.25rem;
}

.mobile #header-logo {
    height: 1.75rem;
}

.mobile #help-button {
    font-size: 1.5rem;
}
</style>
