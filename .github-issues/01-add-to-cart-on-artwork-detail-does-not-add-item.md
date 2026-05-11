### 描述

On the artwork detail page, clicking "Add to Cart" does not add the artwork to the cart. Instead, it navigates directly to the cart page.

### 复现步骤

1. Open any artwork detail page (e.g. `/art/1`)
2. Click the "ADD TO CART" button
3. Observe where you are taken

### 期望行为

Clicking "Add to Cart" should add the current artwork to the shopping cart and provide feedback (e.g. update the cart count in the header, show a confirmation message). The user should stay on the artwork page or be given the option to continue shopping.

### 实际行为

Clicking "Add to Cart" simply navigates to the `/cart` page without adding anything. The cart remains empty. The button is an `<a>` link to the cart page rather than a form that POSTs to the add-to-cart endpoint.
