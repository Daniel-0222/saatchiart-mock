### 描述

The sort dropdown on category pages (e.g. "Sort by: Newest", "Price: Low to High") does not change the order of displayed artworks when a different option is selected.

### 复现步骤

1. Navigate to any category page (e.g. `/paintings`)
2. Click the sort dropdown in the top-right area
3. Select "Price: Low to High"
4. Observe whether the artwork order changes

### 期望行为

Selecting a different sort option should reorder the displayed artworks accordingly. The backend already supports sort parameters (`?sort=price-low`, `?sort=price-high`, `?sort=popular`, `?sort=newest`), so the dropdown should trigger a page reload with the selected sort parameter.

### 实际行为

Selecting a different sort option does nothing. The artwork order remains unchanged. The dropdown has no `onchange` handler or form submission logic.
