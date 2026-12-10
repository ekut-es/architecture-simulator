<!-- The control buttons (step, run, ...) for TOY -->
<script setup>
import { computed, watch } from "vue";

import { useToySimulationStore } from "@/js/toy_simulation_store";
import { useEditorStore } from "@/js/editor_store";
import { toySettings } from "@/js/toy_settings";
import { useIsMobile, useIsMobileLandscape } from "@/js/use_is_mobile";
import MobileMoreMenu from "../MobileMoreMenu.vue";

const simulationStore = useToySimulationStore();
const editorStore = useEditorStore(simulationStore, "toy");
const isMobile = useIsMobile();
const isMobileLandscape = useIsMobileLandscape();

const cantStep = computed(
    () =>
        simulationStore.isRunning ||
        !simulationStore.hasInstructions ||
        simulationStore.isDone ||
        simulationStore.error ||
        editorStore.hasUnparsedChanges.value
);

const disableRun = cantStep;

const disablePause = computed(() => !simulationStore.isRunning);

const disableSingleStep = cantStep;

const disableDoubleStep = computed(
    () => cantStep.value || simulationStore.nextCycle != 1
);

const disableReset = computed(() => simulationStore.isRunning);

const disableUpload = computed(() => simulationStore.hasStarted);

function stepButton() {
    simulationStore.resumePerformanceTimer();
    simulationStore.stepSimulation();
    simulationStore.stopPerformanceTimer();
    simulationStore.syncAll();
}

function doubleStepButton() {
    simulationStore.resumePerformanceTimer();
    simulationStore.doubleStepSimulation();
    simulationStore.stopPerformanceTimer();
    simulationStore.syncAll();
}

function resetButton() {
    simulationStore.resetSimulation();
    editorStore.loadProgram();
}

/**
 * Hide the input field when the simulation starts.
 */
watch(
    () => simulationStore.hasStarted,
    (hasStarted) => {
        toySettings.showInput.value = !hasStarted;
    }
);
</script>

<template>
    <div class="wrapper" :class="{ vertical: isMobileLandscape }">
        <button
            @click="simulationStore.runSimulation()"
            :disabled="disableRun"
            id="button-run-simulation"
            class="btn btn-success me-1"
            title="run"
        >
            <i class="bi bi-play-fill"></i>
        </button>
        <button
            @click="simulationStore.pauseSimulation()"
            :disabled="disablePause"
            id="button-pause-simulation"
            class="btn btn-warning me-1"
            title="pause"
            disabled
        >
            <i class="bi bi-pause-fill"></i>
        </button>
        <button
            @click="stepButton()"
            :disabled="disableSingleStep"
            id="button-step-simulation"
            class="btn btn-primary me-1"
            title="single step"
        >
            <i class="bi bi-skip-end-fill"></i>
        </button>
        <button
            @click="doubleStepButton()"
            :disabled="disableDoubleStep"
            id="button-double-step-simulation"
            class="btn btn-primary me-1"
            title="double step"
        >
            <i class="bi bi-skip-forward-fill"></i>
        </button>
        <button
            @click="resetButton()"
            :disabled="disableReset"
            id="button-reset-simulation"
            class="btn btn-danger me-1"
            title="reset"
        >
            <i class="bi bi-arrow-clockwise"></i>
        </button>
        <button
            @click="editorStore.clickFileSelector()"
            :disabled="disableUpload"
            v-show="!isMobile"
            id="upload-button"
            class="btn btn-secondary me-1"
            title="upload"
        >
            <i class="bi bi-file-earmark-arrow-up"></i>
        </button>
        <button
            @click="editorStore.saveTextAsFile()"
            v-show="!isMobile"
            id="download-button"
            class="btn btn-secondary me-1"
            title="download"
        >
            <i class="bi bi-file-earmark-arrow-down"></i>
        </button>
        <!-- On small screens, upload and download are moved into a dropdown -->
        <MobileMoreMenu
            v-if="isMobile"
            :editor-store="editorStore"
            :disable-upload="disableUpload"
        />
    </div>
</template>

<style scoped>
.wrapper {
    white-space: nowrap;
}

button {
    font-size: 1.5rem;
    padding: 0px 6px;
}

/* landscape mode: vertical bar on the left side */
.wrapper.vertical {
    display: flex;
    flex-direction: column;
    gap: 0.4rem;
}

.wrapper.vertical > button {
    margin-right: 0 !important;
}
</style>
