### 描述

The grid/list view toggle buttons on the category page do not change the artwork display layout.

### 复现步骤

1. Navigate to any category page (e.g. `/paintings`)
2. Locate the view toggle buttons (grid and list icons) in the sort bar area
3. Click the list view button (the one with horizontal lines)
4. Observe whether the artwork display changes

### 期望行为

Clicking the list view button should switch the artwork display from a grid layout to a list layout (showing artwork image, title, artist, and details in a horizontal row). Clicking back to grid view should restore the grid layout. On the original Saatchi Art site, both viewing modes are functional.

### 实际行为

The view toggle buttons have no JavaScript handlers. Clicking the list view button does nothing - the grid layout remains unchanged. The CSS class "active" stays on the grid button.
