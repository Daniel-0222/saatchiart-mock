### 描述

The "Proceed to Checkout" button on the Cart page links to `#` and does not initiate any checkout flow.

### 复现步骤

1. Add items to the cart (using the `/cart/add/<id>` endpoint)
2. Navigate to the Cart page (`/cart`)
3. Click the "PROCEED TO CHECKOUT" button in the Order Summary section

### 期望行为

Clicking "Proceed to Checkout" should navigate to a checkout page where the user can enter shipping and payment information to complete their purchase. On the original Saatchi Art site, this begins a multi-step checkout process.

### 实际行为

The button links to `#`, so nothing happens. There is no checkout page or flow implemented in the application.
