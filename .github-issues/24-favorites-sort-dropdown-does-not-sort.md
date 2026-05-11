### 描述

The Favorites page sort dropdown ("Recently Added", "Price: Low to High", "Price: High to Low") does not change the order of displayed favorites.

### 复现步骤

1. Add multiple artworks to favorites
2. Navigate to the Favorites page (`/favorites`)
3. Use the sort dropdown to select "Price: Low to High"
4. Observe whether the order of artworks changes

### 期望行为

Selecting a different sort option should reorder the displayed favorite artworks. On the original Saatchi Art site, favorites can be sorted by different criteria.

### 实际行为

The dropdown has no effect. There is no `onchange` handler, and the backend favorites endpoint does not accept sort parameters. The favorites are always displayed in the order they were added (newest first).
