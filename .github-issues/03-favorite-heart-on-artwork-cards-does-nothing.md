### 描述

The heart icon that appears when hovering over artwork cards (on homepage, category pages, search results, etc.) does not add the artwork to favorites.

### 复现步骤

1. Go to the homepage or any category page
2. Hover over an artwork card to reveal the heart icon in the top-right corner
3. Click the heart icon
4. Navigate to the Favorites page to check

### 期望行为

Clicking the heart icon on an artwork card should add that artwork to the user's favorites. The icon should change to indicate the item is favorited (e.g. filled heart). On the original Saatchi Art site, this is a quick way to save artworks without leaving the browse view.

### 实际行为

The heart icon is purely visual. Clicking it does nothing - no request is sent, no feedback is given, and no artwork is saved to favorites.
