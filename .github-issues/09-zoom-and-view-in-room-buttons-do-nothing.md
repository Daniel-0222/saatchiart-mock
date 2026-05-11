### 描述

The "Zoom" and "View in Room" buttons on the artwork detail page do not perform any action when clicked.

### 复现步骤

1. Open any artwork detail page (e.g. `/art/1`)
2. Below the artwork image, click the "Zoom" button
3. Observe the result
4. Click the "View in Room" button
5. Observe the result

### 期望行为

- "Zoom" should enlarge the artwork image, allowing the user to see details at higher resolution (e.g. opening a lightbox or fullscreen view).
- "View in Room" should open a room visualization tool where the user can see how the artwork would look on a wall in a room setting. On the original Saatchi Art site, this is a key feature that helps buyers make purchasing decisions.

### 实际行为

Neither button does anything when clicked. They have no JavaScript handlers or functionality attached.
