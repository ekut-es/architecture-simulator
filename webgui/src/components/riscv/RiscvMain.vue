<!-- The main component for riscv. -->
<script setup>
import { onUnmounted, ref, watch, computed } from "vue";

import RiscvControlBar from "./RiscvControlBar.vue";
import CodeEditor from "../CodeEditor.vue";
import RiscvMemoryTable from "./RiscvMemoryTable.vue";
import RiscvRegistersOutput from "./RiscvRegistersOutput.vue";
import RiscvVisualization from "./RiscvVisualization.vue";
import CacheView from "./CacheView.vue";
import MobilePanelTabs from "../MobilePanelTabs.vue";
// import SvgVisualization from '../SvgVisualization.vue';

import { useRiscvSimulationStore } from "@/js/riscv_simulation_store";
import fiveStageVisualizationPath from "/src/img/riscv_five_stage_pipeline.svg";
import singleStageVisualizationPath from "/src/img/riscv_single_stage_pipeline.svg";
import { riscvSettings } from "@/js/riscv_settings";
import { onMounted } from "vue";
import { ArchsimSplit } from "@/js/archsim-split";
import { useIsMobile, useIsMobileLandscape } from "@/js/use_is_mobile";

const simulationStore = useRiscvSimulationStore();
const isMobile = useIsMobile();
const isMobileLandscape = useIsMobileLandscape();

// Mobile layout: only one element (selected via tabs) is visible at a time.
const visualizationTabs = ["Processor", "Data Cache", "Instruction Cache"];
const activeTab = ref("input");
const mobileTabs = computed(() => {
    const tabs = [
        { key: "input", label: "Code", icon: "bi-code-slash" },
        { key: "memory", label: "Memory", icon: "bi-memory" },
        { key: "registers", label: "Registers", icon: "bi-list-ol" },
        { key: "Processor", label: "Processor", icon: "bi-cpu" },
    ];
    if (
        riscvSettings.dataCache.value.enable &&
        !riscvSettings.dataCacheTooBig.value
    ) {
        tabs.push({ key: "Data Cache", label: "D-Cache", icon: "bi-database" });
    }
    if (
        riscvSettings.instructionCache.value.enable &&
        !riscvSettings.instructionCacheTooBig.value
    ) {
        tabs.push({
            key: "Instruction Cache",
            label: "I-Cache",
            icon: "bi-journal-code",
        });
    }
    return tabs;
});
const visualizationTabActive = computed(() =>
    visualizationTabs.includes(activeTab.value)
);

// Select the processor if the tab of a disabled cache is active.
watch(mobileTabs, (tabs) => {
    if (!tabs.some((tab) => tab.key === activeTab.value)) {
        activeTab.value = "Processor";
    }
});

// The last visualization selected via the tabs. Kept while other tabs are
// active, so that the visualization does not have to be reloaded.
const mobileVisSelection = ref("Processor");
watch(activeTab, (tab) => {
    if (visualizationTabs.includes(tab)) {
        mobileVisSelection.value = tab;
    }
});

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
    isMobile.value ? activeTab.value === "input" : riscvSettings.showInput.value
);
const showMemory = computed(() =>
    isMobile.value
        ? activeTab.value === "memory"
        : riscvSettings.showMemory.value
);
const showRegistersOutput = computed(() =>
    isMobile.value
        ? activeTab.value === "registers"
        : riscvSettings.showRegistersOutput.value
);
const visSelection = computed(() =>
    isMobile.value
        ? mobileVisSelection.value
        : riscvSettings.visContainerSelection.value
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

const visualizationsContainerPopulated = computed(() =>
    isMobile.value
        ? visualizationTabActive.value
        : visSelection.value !== "None"
);
const enableSplit = computed(
    () =>
        !isMobile.value &&
        textContainerPopulated.value &&
        visualizationsContainerPopulated.value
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
        <RiscvControlBar />

        <div
            ref="mainContentContainer"
            id="riscv-main-content-container"
            :class="isMobile ? 'd-flex flex-column mobile' : 'd-flex'"
        >
            <div
                ref="textContentContainer"
                :class="
                    textContainerPopulated ? 'd-flex flex-grow-1' : 'd-none'
                "
                id="riscv-text-content-container"
            >
                <CodeEditor
                    class="editor"
                    :simulation-store="simulationStore"
                    isa-name="riscv"
                    v-show="showInput"
                />
                <RiscvMemoryTable class="memory" v-show="showMemory" />
                <RiscvRegistersOutput
                    class="reg-output"
                    v-show="showRegistersOutput"
                />
            </div>
            <div
                :class="{ 'flex-grow-1': !textContainerPopulated }"
                v-show="visualizationsContainerPopulated"
                ref="visualizationsContainer"
                id="riscv-visualizations-container"
            >
                <div
                    class="processor-view-wrapper"
                    v-if="visSelection == 'Processor'"
                >
                    <RiscvVisualization
                        v-if="
                            riscvSettings.pipelineMode.value ===
                            'five_stage_pipeline'
                        "
                        :path="fiveStageVisualizationPath"
                        :simulation-store="simulationStore"
                    />
                    <RiscvVisualization
                        v-if="
                            riscvSettings.pipelineMode.value ===
                            'single_stage_pipeline'
                        "
                        :path="singleStageVisualizationPath"
                        :simulation-store="simulationStore"
                    />
                </div>
                <div
                    v-if="
                        visSelection === 'Data Cache' ||
                        visSelection === 'Instruction Cache'
                    "
                    class="cache-view-wrapper"
                >
                    <CacheView
                        v-if="visSelection === 'Data Cache'"
                        :cache-entries="simulationStore.dataCacheEntries"
                        :cache-settings="riscvSettings.dataCache.value"
                        :is-data-cache="true"
                        :cache-stats="simulationStore.dataCacheStats"
                    ></CacheView>
                    <CacheView
                        v-if="visSelection === 'Instruction Cache'"
                        :cache-entries="simulationStore.instructionCacheEntries"
                        :cache-settings="riscvSettings.instructionCache.value"
                        :is-data-cache="false"
                        :cache-stats="simulationStore.instructionCacheStats"
                    ></CacheView>
                </div>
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

#riscv-main-content-container {
    flex: 1;
    min-height: 0;
    min-width: 0;
}

#riscv-text-content-container,
#riscv-visualizations-container {
    padding: 1em;
    height: 100%;
}

#riscv-text-content-container {
    gap: 1em;
    overflow: auto;
}

.processor-view-wrapper {
    height: 100%;
}

.cache-view-wrapper {
    height: 100%;
    overflow: auto;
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

.mobile #riscv-text-content-container,
.mobile #riscv-visualizations-container {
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

.mobile #riscv-visualizations-container {
    overflow: auto;
}

/* Keep the processor readable, scroll horizontally instead. */
.mobile .processor-view-wrapper {
    min-width: 700px;
}
</style>
