<!-- An icon that will show the performance metrics on hover or click. -->
<script setup>
import { computed } from "vue";

import IconTooltip from "./IconTooltip.vue";
import { useIsMobileLandscape } from "@/js/use_is_mobile";

const props = defineProps(["simulationStore", "additionalMessageGetter"]);

const isMobileLandscape = useIsMobileLandscape();

// in landscape mode, the icon is at the bottom of the control bar on the left
const options = computed(() => {
    const placement = isMobileLandscape.value ? "right" : "bottom";
    return {
        animation: false, // prevents flickering when updating the content
        placement: placement,
        fallbackPlacements: [placement],
        customClass: "archsim-performance-metrics-tooltip",
    };
});

let output = computed(() => {
    let message = props.simulationStore.performanceMetricsStr;
    if (typeof props.additionalMessageGetter !== "undefined") {
        message += props.additionalMessageGetter();
    }
    return message;
});
</script>

<template>
    <IconTooltip :options :message="output" icon-name="bi-speedometer" />
</template>
