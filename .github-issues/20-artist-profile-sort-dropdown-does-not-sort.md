### 描述

The sort dropdown on the artist profile page does not change the order of displayed artworks.

### 复现步骤

1. Navigate to any artist profile page (e.g. `/artist/1`)
2. Locate the sort dropdown above the artwork grid (showing "Newest" by default)
3. Change it to "Price: Low to High"
4. Observe whether the artwork order changes

### 期望行为

Selecting a different sort option should reorder the artist's artworks accordingly. The backend supports `?sort=price-low`, `?sort=price-high`, `?sort=popular`, and `?sort=newest`.

### 实际行为

Changing the sort option does nothing. The dropdown has no `onchange` handler to trigger a page reload with the selected sort parameter.
