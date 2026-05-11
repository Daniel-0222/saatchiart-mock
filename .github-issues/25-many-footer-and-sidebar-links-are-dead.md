### 描述

Multiple links in the footer (Help Center, Shipping & Returns, Authenticity Guarantee, Contact Us, Gift Cards, Sell Your Art, Artist Handbook, etc.) and sidebar navigation (Order History, Addresses, Payment Methods, Notifications) all point to `#` and do not lead to any real page.

### 复现步骤

1. Scroll to the footer on any page
2. Click "Help Center" under the Support column
3. Observe the result
4. Try clicking other links: "Shipping & Returns", "Contact Us", "Gift Cards", "Sell Your Art", etc.
5. Also go to the Profile page and try "Order History", "Addresses", "Payment Methods", "Notifications" in the sidebar

### 期望行为

Each link should navigate to a relevant page with appropriate content. On the original Saatchi Art site, these are functional pages providing information and features for users.

### 实际行为

All of these links have `href="#"` and do nothing when clicked. The page simply scrolls to the top. There are no corresponding routes or templates for these pages.
