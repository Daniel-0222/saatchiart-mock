### 描述

On the Favorites page, the "Remove from Favorites" button (heart icon) that appears on hover does not actually remove items from the favorites list.

### 复现步骤

1. Add artworks to favorites (via the `/favorites/add/<id>` endpoint manually or through the cart's "Move to Favorites" feature)
2. Go to the Favorites page (`/favorites`)
3. Hover over a favorited artwork card to reveal the filled heart icon
4. Click the heart icon to remove the item
5. Observe whether the item disappears from the list

### 期望行为

Clicking the remove button should remove the artwork from favorites, update the count shown in the header, and remove the card from the grid (ideally with a smooth animation). On the original Saatchi Art site, removing favorites is instant with visual feedback.

### 实际行为

The remove button is a `<button>` with no form action or JavaScript handler. Clicking it does nothing. The item remains in the favorites list.
