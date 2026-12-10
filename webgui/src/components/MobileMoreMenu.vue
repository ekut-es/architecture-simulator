<!-- Dropdown with the actions that don't fit into the control bar in the mobile layout. -->
<script setup>
/**
 * editorStore: the editor store used for uploading and downloading.
 * disableUpload: whether the upload action is disabled.
 */
const props = defineProps({ editorStore: Object, disableUpload: Boolean });
</script>

<template>
    <div class="more-menu dropdown">
        <button
            class="btn btn-secondary more-button"
            data-bs-toggle="dropdown"
            aria-expanded="false"
            title="more"
        >
            <i class="bi bi-three-dots"></i>
        </button>
        <ul class="dropdown-menu">
            <li>
                <button
                    class="dropdown-item"
                    @click="editorStore.clickFileSelector()"
                    :disabled="disableUpload"
                >
                    <i class="bi bi-file-earmark-arrow-up me-2"></i>Upload
                </button>
            </li>
            <li>
                <button
                    class="dropdown-item"
                    @click="editorStore.saveTextAsFile()"
                >
                    <i class="bi bi-file-earmark-arrow-down me-2"></i>Download
                </button>
            </li>
        </ul>
    </div>
</template>

<style scoped>
.more-menu {
    display: inline-block;
}

.more-button {
    font-size: 1.5rem;
    padding: 0px 4px;
}

.dropdown-item {
    padding: 0.5em 1em;
}
</style>
