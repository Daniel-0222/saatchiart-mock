### 描述

The heart/favorite button on the artwork detail page does not add the artwork to favorites. It is a non-functional button with no action.

### 复现步骤

1. Open any artwork detail page (e.g. `/art/1`)
2. Click the heart icon button next to the "Add to Cart" button
3. Observe the result

### 期望行为

Clicking the favorite button should add the artwork to the user's favorites list. The heart icon should fill in or change appearance to indicate the item has been favorited, and the favorites count should update.

### 实际行为

Nothing happens when the button is clicked. The button has no form action, no JavaScript handler, and no connection to the favorites API endpoint. It is purely decorative.
