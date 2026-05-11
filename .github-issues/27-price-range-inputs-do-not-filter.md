### 描述

The price range input fields on the category page filter sidebar (min/max price text inputs) do not trigger any filtering when values are entered.

### 复现步骤

1. Navigate to any category page (e.g. `/paintings`)
2. In the left sidebar under "Price Range", enter "500" in the first input field and "2000" in the second field
3. Press Enter or click elsewhere
4. Observe whether the artworks filter to the specified price range

### 期望行为

Entering a price range and submitting should filter the artwork grid to only show items within that range. The backend supports `?min_price=500&max_price=2000` query parameters for price filtering.

### 实际行为

The price input fields accept text but have no submit mechanism. There is no form wrapping the filters, no "Apply" button, and no JavaScript to read the values and update the URL. The artworks remain unfiltered.
