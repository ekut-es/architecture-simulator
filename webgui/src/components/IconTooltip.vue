<!-- A bootstrap tooltip component with an icon and text. -->
<script setup>
import { onBeforeUnmount, onMounted, ref, watch } from "vue";
import { Tooltip } from "bootstrap";

const props = defineProps(["message", "iconName", "options"]);

// dynamically change the content of the tooltip
watch(
    () => props.message,
    (msg) => {
        try {
            tooltipObject.setContent({ ".tooltip-inner": msg });
        } catch (err) {
            if (err instanceof TypeError) {
                console.log(
                    "Ignored TypeError on tooltipObject: " + err.message
                );
            } else {
                throw err;
            }
        }
    }
);

const initialMessage = props.message;

const tooltipElement = ref(null);
let tooltipObject = null;

/**
 * Creates the tooltip object with the current options.
 */
function createTooltip() {
    let options = {
        trigger: "hover click focus",
    };
    if (props.options) {
        options = { ...options, ...props.options };
    }
    tooltipObject = new Tooltip(tooltipElement.value, options);
}

onMounted(createTooltip);

// bootstrap can't change the options of a tooltip, so it has to be recreated
watch(
    () => props.options,
    () => {
        tooltipObject.dispose();
        createTooltip();
        tooltipObject.setContent({ ".tooltip-inner": props.message });
    }
);

onBeforeUnmount(() => {
    tooltipObject.hide();
});
</script>

<template>
    <span
        ref="tooltipElement"
        data-bs-toggle="tooltip"
        :data-bs-title="initialMessage"
    >
        <i :class="'bi ' + props.iconName"></i>
        <slot></slot>
    </span>
</template>
