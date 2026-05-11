### 描述

The collection detail page sort dropdown ("Curated Order", "Newest", "Price: Low to High", "Price: High to Low") does not change the artwork order.

### 复现步骤

1. Navigate to any collection detail page (e.g. `/collections/1`)
2. Locate the sort dropdown above the artwork grid
3. Change the sort option to "Price: Low to High"
4. Observe whether the artwork order changes

### 期望行为

Selecting a different sort option should reorder the artworks within the collection. The backend collection detail endpoint should accept a sort parameter.

### 实际行为

The dropdown has no `onchange` event handler. Changing the selection does nothing. The artworks remain in their original database order.
