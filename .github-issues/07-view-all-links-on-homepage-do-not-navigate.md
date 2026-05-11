### 描述

The "View All" links in the "Trending Now" and "New This Week" sections on the homepage point to `#` and do not navigate anywhere.

### 复现步骤

1. Go to the homepage (`/`)
2. Scroll down to the "Trending Now" section
3. Click the "View All" link on the right side of the section header
4. Repeat for the "New This Week" section

### 期望行为

The "View All" link should navigate to a page showing all trending or new artworks, such as a category page sorted by popularity or recency.

### 实际行为

Clicking "View All" does nothing because the link href is `#`. The page scrolls to the top instead of navigating.
