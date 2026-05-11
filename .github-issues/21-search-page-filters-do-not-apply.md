### 描述

The search results page and category page filter checkboxes do not apply filters. On the search results page specifically, the filter sidebar (Category, Price Range, Medium, Size) has no effect.

### 复现步骤

1. Search for any term (e.g. "landscape")
2. On the search results page, check "Photography" under the Category filter
3. Check "Under $500" under Price Range
4. Observe whether the results update

### 期望行为

Checking filter options should narrow down the search results to match the selected criteria. The result count should update and only matching artworks should be displayed.

### 实际行为

The checkboxes can be toggled visually but have no effect on the displayed results. There is no JavaScript to handle filter changes and submit them as URL parameters. The backend does support these filters, but the UI never sends them.
