<!-- A checkbox button that shall be used in a button group for toggling the visibility of elements. -->
<script setup>
/**
 * The ref that holds the show-state of the respective element.
 */
const setting = defineModel();
/**
 * baseId: unique id so that the button knows what label it is for.
 * icon: optional bootstrap icon name, shown instead of the text on narrow screens.
 * title: tooltip of the button, needed if the icon is used.
 */
const props = defineProps({ baseId: String, icon: String, title: String });

// used for making the button (un-)checked by default.
const checked = setting.value;
</script>

<template>
    <input
        type="checkbox"
        class="btn-check"
        :id="baseId"
        autocomplete="off"
        :checked="checked"
        v-model="setting"
    />
    <label class="btn toggle-button" :for="baseId" :title="title">
        <i v-if="icon" class="bi d-lg-none" :class="icon"></i>
        <span :class="{ 'd-none d-lg-inline': icon }"><slot></slot></span>
    </label>
</template>

<style scoped>
/* not selected: light blue, selected: dark blue, both lighter than the control bar */
.toggle-button {
    --bs-btn-color: #ffffff;
    --bs-btn-bg: #5c6bc0;
    --bs-btn-border-color: #5c6bc0;
    --bs-btn-hover-color: #ffffff;
    --bs-btn-hover-bg: #45519f;
    --bs-btn-hover-border-color: #5c6bc0;
    --bs-btn-active-color: #ffffff;
    --bs-btn-active-bg: #303a8c;
    --bs-btn-active-border-color: #5c6bc0;
}
</style>
