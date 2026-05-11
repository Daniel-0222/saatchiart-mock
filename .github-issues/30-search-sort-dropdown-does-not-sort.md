### 描述

The search sort dropdown on the search results page does not change the order of results.

### 复现步骤

1. Search for any term (e.g. "landscape")
2. On the results page, locate the sort dropdown (showing "Relevance" by default)
3. Change it to "Price: Low to High"
4. Observe whether the results reorder

### 期望行为

Selecting a different sort option should reorder the search results. The backend supports `?sort=price-low`, `?sort=price-high`, `?sort=newest`, and `?sort=relevance` parameters.

### 实际行为

The dropdown has no `onchange` handler. Changing the selection does nothing. The results remain in their original order.
