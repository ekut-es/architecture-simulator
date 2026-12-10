<!-- The main component for TOY. -->
<script setup>
import { ref, onMounted, onUnmounted, computed, watch } from "vue";

import ToyControlBar from "./ToyControlBar.vue";
import CodeEditor from "../CodeEditor.vue";
import SvgVisualization from "../SvgVisualization.vue";
import MobilePanelTabs from "../MobilePanelTabs.vue";

import { ArchsimSplit } from "@/js/archsim-split";
import { useIsMobile, useIsMobileLandscape } from "@/js/use_is_mobile";
import { useToySimulationStore } from "@/js/toy_simulation_store";
import svgPath from "/src/img/toy_structure.svg";
import { toySettings } from "@/js/toy_settings";
import ToyMemoryTable from "./ToyMemoryTable.vue";
import ToyRegistersOutput from "./ToyRegistersOutput.vue";

const simulationStore = useToySimulationStore();
const isMobile = useIsMobile();
const isMobileLandscape = useIsMobileLandscape();

// Mobile layout: only one element (selected via tabs) is visible at a time.
const activeTab = ref("input");
const mobileTabs = [
    { key: "input", label: "Code", icon: "bi-code-slash" },
    { key: "memory", label: "Memory", icon: "bi-memory" },
    { key: "registers", label: "Registers", icon: "bi-list-ol" },
    { key: "visualization", label: "Processor", icon: "bi-cpu" },
];

// Leave the editor for the registers when the simulation starts,
// show the input after a reset.
watch(
    () => simulationStore.hasStarted,
    (hasStarted) => {
        if (!hasStarted) {
            activeTab.value = "input";
        } else if (activeTab.value === "input") {
            activeTab.value = "registers";
        }
    }
);

const showInput = computed(() =>
    isMobile.value ? activeTab.value === "input" : toySettings.showInput.value
);
const showMemory = computed(() =>
    isMobile.value ? activeTab.value === "memory" : toySettings.showMemory.value
);
const showRegistersOutput = computed(() =>
    isMobile.value
        ? activeTab.value === "registers"
        : toySettings.showRegistersOutput.value
);
const showVisualization = computed(() =>
    isMobile.value
        ? activeTab.value === "visualization"
        : toySettings.showVisualization.value
);

// component refs
const mainContentContainer = ref(null);
const textContentContainer = ref(null);
const visualizationsContainer = ref(null);

// Holds the ArchsimSplit
let split = null;

// Values that are needed for controlling the split
const textContainerPopulated = computed(
    () => showInput.value || showMemory.value || showRegistersOutput.value
);

const enableSplit = computed(
    () =>
        !isMobile.value &&
        textContainerPopulated.value &&
        showVisualization.value
);

// Creates or disables the split when enableSplit changes.
watch(enableSplit, (enable) => {
    if (split === null) {
        return;
    }

    if (enable) {
        split.createSplit();
    } else {
        split.destroySplit();
    }
});

// Create an ArchsimSplit and activate it if desired.
onMounted(() => {
    split = new ArchsimSplit(
        mainContentContainer.value,
        textContentContainer.value,
        visualizationsContainer.value
    );
    if (enableSplit.value) {
        split.createSplit();
    }
});

// destroy the split when unmounting
onUnmounted(() => {
    split.destroyObject();
});
</script>

<template>
    <!-- control bar, content and tabs: stacked, or the tabs on the right in landscape mode -->
    <div class="main-layout" :class="{ landscape: isMobileLandscape }">
        <ToyControlBar />

        <div
            ref="mainContentContainer"
            id="toy-main-content-container"
            :class="isMobile ? 'd-flex flex-column mobile' : 'd-flex'"
        >
            <div
                ref="textContentContainer"
                id="toy-text-content-container"
                :class="
                    textContainerPopulated ? 'd-flex flex-grow-1' : 'd-none'
                "
            >
                <CodeEditor
                    class="editor"
                    :simulation-store="simulationStore"
                    isa-name="toy"
                    v-show="showInput"
                />
                <ToyMemoryTable class="memory" v-show="showMemory" />
                <ToyRegistersOutput
                    class="reg-output"
                    v-show="showRegistersOutput"
                />
            </div>
            <div
                :class="{ 'flex-grow-1': !textContainerPopulated }"
                v-show="showVisualization"
                ref="visualizationsContainer"
                id="toy-visualizations-container"
            >
                <SvgVisualization
                    class="toy-visualization"
                    :simulation-store="simulationStore"
                    :path="svgPath"
                />
            </div>
        </div>

        <MobilePanelTabs
            v-if="isMobile"
            v-model="activeTab"
            :tabs="mobileTabs"
            :vertical="isMobileLandscape"
        />
    </div>
</template>

<style scoped>
.main-layout {
    flex: 1;
    min-height: 0;
    display: flex;
    flex-direction: column;
}

/* the control bar spans the whole width, the tabs are on the right */
.main-layout.landscape {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    grid-template-rows: auto minmax(0, 1fr);
}

.main-layout.landscape > :first-child {
    grid-column: 1 / -1;
}

#toy-main-content-container {
    flex: 1;
    min-height: 0;
    min-width: 0;
}

#toy-text-content-container,
#toy-visualizations-container {
    padding: 1em;
    height: 100%;
}

#toy-text-content-container {
    overflow-x: auto;
    gap: 1em;
}

.editor {
    min-width: 20em;
}

.memory,
.reg-output {
    flex: 0 0 auto;
    overflow: hidden;
}

/* Mobile layout: the single visible element fills the screen. */

.mobile #toy-text-content-container,
.mobile #toy-visualizations-container {
    flex: 1 1 auto;
    min-height: 0;
    padding: 0.5em;
}

.mobile .editor,
.mobile .memory,
.mobile .reg-output {
    flex: 1 1 auto;
    min-width: 0;
}

.mobile #toy-visualizations-container {
    overflow: auto;
}

/* Keep the processor readable, scroll horizontally instead. */
.mobile .toy-visualization {
    min-width: 600px;
}
</style>
