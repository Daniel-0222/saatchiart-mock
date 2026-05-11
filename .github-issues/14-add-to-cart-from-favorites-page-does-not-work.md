### 描述

On the Favorites page, the "Add to Cart" button on each favorited artwork card does not add the item to the cart.

### 复现步骤

1. Navigate to the Favorites page (`/favorites`)
2. Click the "ADD TO CART" button on any artwork card
3. Check the cart icon count in the header
4. Navigate to the Cart page

### 期望行为

Clicking "Add to Cart" should add the artwork to the shopping cart, update the cart count badge in the header, and optionally provide visual feedback (e.g. button text changes to "Added" or a toast notification appears).

### 实际行为

The "Add to Cart" button is a plain `<button>` with no form submission or JavaScript handler. Nothing happens when clicked. The cart remains unchanged.
