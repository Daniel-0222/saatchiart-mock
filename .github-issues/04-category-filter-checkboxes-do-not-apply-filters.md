### 描述

On category pages (e.g. Paintings, Photography), the sidebar filter checkboxes for Medium, Style, Subject, Size, Orientation, and Price Range do not actually filter the artworks displayed.

### 复现步骤

1. Navigate to any category page (e.g. `/paintings`)
2. In the left sidebar, check a filter checkbox such as "Oil" under Medium
3. Observe whether the artwork grid updates

### 期望行为

Checking a filter checkbox should filter the displayed artworks to match the selected criteria. The results count should update, and active filter tags should appear above the grid. On the original Saatchi Art site, selecting filters dynamically updates the artwork listing.

### 实际行为

Checking any filter checkbox has no effect. The artworks displayed remain unchanged. There is no JavaScript to handle checkbox changes and no form submission to update the URL with filter parameters. The backend supports filtering via query parameters, but the frontend never sends them.
