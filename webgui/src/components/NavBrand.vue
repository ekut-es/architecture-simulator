<!-- Logo and title at the start of the control bar. -->
<script setup>
import { globalSettings } from "@/js/global_settings";
import { useIsMobile } from "@/js/use_is_mobile";
// white version of favicon.svg, the background is added via css
import logoUrl from "@/img/logo_header.svg";

const isMobile = useIsMobile();
</script>

<template>
    <div class="brand">
        <img
            class="logo"
            :class="{ small: isMobile }"
            :src="logoUrl"
            alt="OpenArchSim logo"
        />
        <div class="title">
            <span class="product">OpenArchSim</span>
            <span class="isa">{{ globalSettings.selectedIsaName }}</span>
        </div>
    </div>
</template>

<style scoped>
.brand {
    display: flex;
    align-items: center;
    flex-shrink: 0;
}

.logo {
    height: 2.4rem;
    padding: 0.25rem;
    border-radius: 0.375rem;
    background-color: var(--uni-red-color);
}

.logo.small {
    height: 2.1rem;
}

.title {
    display: flex;
    flex-direction: column;
    margin-left: 0.5rem;
    line-height: 1.1;
    color: white;
    white-space: nowrap;
}

.product {
    font-size: 0.8rem;
    opacity: 0.8;
}

.isa {
    font-size: 1.2rem;
    font-weight: bold;
}

/* not enough space for the title next to all the controls */
@media (max-width: 1199.98px) {
    .title {
        display: none;
    }
}
</style>
