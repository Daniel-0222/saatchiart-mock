### 描述

On category pages, the "Clear All" button in the active filters section only removes the visual tag elements but does not actually clear the applied URL filters or refresh the results.

### 复现步骤

1. Navigate to a category page with filters applied via URL, e.g. `/paintings?medium=oil&style=abstract`
2. Observe the active filter tags displayed above the artwork grid
3. Click the "Clear All" button
4. Observe whether the page reloads without filters

### 期望行为

Clicking "Clear All" should remove all active filters and reload the page showing unfiltered results. The URL should be cleaned of filter parameters.

### 实际行为

The "Clear All" button is a `<button>` element with no handler. The individual "x" buttons on filter tags only remove the DOM element visually via `this.parentElement.remove()` but do not update the URL or trigger a new request. The filtered results remain unchanged.
