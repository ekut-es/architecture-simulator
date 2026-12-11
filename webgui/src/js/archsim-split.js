import Split from "split.js";

/**
 * Manages a split between two HTML elements that the user can resize.
 *
 * Utilises split.js.
 *
 * The split will be horizontal or vertical, depending on the device aspect ratio.
 * There is also a resize listener that changes the direction if needed.
 *
 * Because of this listener, you have to explicitly destroy objects of this class
 * (otherwise js cant garbage collect it).
 */
export class ArchsimSplit {
    /**
     * @param {Node} container Container of the split. Must already be a flex container, otherwise the split won't work.
     * @param {Node} firstElement First element that should be resizable
     * @param {Node} secondElement Second element that should be resizable
     * @param {function(string): {min: number, max: number}} [sizeLimitsGetter] Optional
     *      function that returns the minimum and maximum size of the first element in px
     *      for the given direction ("horizontal" or "vertical"). max may be Infinity.
     *      It is called whenever the split is (re)created.
     */
    constructor(
        container,
        firstElement,
        secondElement,
        sizeLimitsGetter = null
    ) {
        /**
         * Whether the split is currently activated.
         */
        this.isActive = false;
        this.splitInstance = null;
        this.container = container;
        this.firstElement = firstElement;
        this.secondElement = secondElement;
        this.sizeLimitsGetter = sizeLimitsGetter;
        /**
         * The sizes (in percent) and direction of the last split that was not fixed,
         * so that the user's choice survives recreating the split.
         */
        this.lastSizes = null;
        this.lastDirection = null;
        /**
         * The minimum size of the first element (in percent) of the last split that was not fixed.
         */
        this.lastMinPercent = null;
        /**
         * Whether the split can't be moved because the first element has a fixed size.
         */
        this.isFixed = false;
        // bind this to handleResize so that we can use it in an event listener
        // and so we can destroy the event listener later
        this.handleResize = this.handleResize.bind(this);
        window.addEventListener("resize", this.handleResize);
    }

    /**
     * Destroys the split and also removes the resize event listener so
     * that this object no longer does anything and js can garbage collect it.
     */
    destroyObject() {
        this.destroySplit();
        removeEventListener("resize", this.handleResize);
    }

    /**
     * Creates a SplitJS split between the given elements.
     * Will be horizontal or vertical depending on the window size.
     *
     * Calling this function while the split is active won't do anything.
     */
    createSplit() {
        if (this.isActive) {
            return;
        }

        const direction =
            window.innerWidth < window.innerHeight ? "vertical" : "horizontal";
        if (direction === "vertical") {
            this.container.classList.add("flex-column");
        }
        const options = {
            direction: direction,
            snapOffset: 0,
        };
        let sizes = [50, 50];
        if (this.lastDirection === direction) {
            if (this.lastSizes !== null) {
                sizes = this.lastSizes;
            }
        } else {
            this.lastMinPercent = null;
        }
        this.isFixed = false;
        if (this.sizeLimitsGetter !== null) {
            const limits = this.sizeLimitsGetter(direction);
            // 100 is the default of split.js
            options.minSize = [limits.min, 100];
            options.maxSize = [limits.max, Infinity];
            const containerSize =
                direction === "vertical"
                    ? this.container.clientHeight
                    : this.container.clientWidth;
            // converts px to percent, the first element also contains half of the gutter (default: 10px)
            const toPercent = (size) =>
                Math.min(((size + 5) / containerSize) * 100, 100);
            const minPercent = toPercent(limits.min);
            if (limits.max !== Infinity) {
                // The first element can't use more space, so the split can't be moved.
                // The user's choice (lastSizes) is kept for later.
                const maxPercent = toPercent(limits.max);
                sizes = [maxPercent, 100 - maxPercent];
                this.isFixed = true;
            } else {
                // Enlarge the first element if needed. split.js would do this as well,
                // but without shrinking the second element accordingly.
                // If the first element had its minimum size, it keeps following it,
                // e.g. it shrinks when elements are hidden.
                const wasAtMinimum =
                    this.lastMinPercent !== null &&
                    sizes[0] <= this.lastMinPercent + 0.5;
                if (sizes[0] < minPercent || wasAtMinimum) {
                    sizes = [minPercent, 100 - minPercent];
                }
                this.lastMinPercent = minPercent;
            }
        }
        options.sizes = sizes;
        this.splitInstance = Split(
            ["#" + this.firstElement.id, "#" + this.secondElement.id],
            options
        );
        this.lastDirection = direction;
        this.isActive = true;
    }

    /**
     * Destroys the split. Removes the added css classes.
     * Does not do anything if the split was not constructed in the first place.
     */
    destroySplit() {
        if (this.isActive) {
            if (!this.isFixed) {
                this.lastSizes = this.splitInstance.getSizes();
            }
            this.splitInstance.destroy();
            this.splitInstance = null;
            this.container.classList.remove("flex-column");
            this.isActive = false;
        }
    }

    /**
     * Recreates the split, e.g. because the minimum size changed.
     * Does not do anything if the split is not active.
     */
    recreateSplit() {
        if (this.isActive) {
            this.destroySplit();
            this.createSplit();
        }
    }

    /**
     * Check the viewport dimensions and switch between vertical and horizontal split if applicable.
     * Does not do anything if the split was not constructed in the first place.
     */
    handleResize() {
        if (!this.isActive) {
            return;
        }
        if (this.sizeLimitsGetter !== null) {
            // the size limits in px has to be checked against the new size
            this.recreateSplit();
            return;
        }
        if (
            (this.container.classList.contains("flex-column") &&
                window.innerWidth >= window.innerHeight) ||
            (!this.container.classList.contains("flex-column") &&
                window.innerWidth < window.innerHeight)
        ) {
            this.destroySplit();
            this.createSplit();
        }
    }
}
