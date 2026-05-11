### 描述

On the search results page, the tab links "All", "Artworks", "Artists", "Collections" do not filter results by type.

### 复现步骤

1. Perform a search using the header search bar (e.g. search for "abstract")
2. On the search results page, observe the tabs: "All", "Artworks", "Artists", "Collections"
3. Click on "Artists"
4. Click on "Collections"

### 期望行为

Clicking a tab should filter the search results to show only that type of content. The "Artists" tab should show matching artist profiles, and "Collections" should show matching collections. On the original Saatchi Art site, search results are segmented by content type.

### 实际行为

All tab links point to `#` and do nothing when clicked. The results always show artworks regardless of which tab appears selected. There is no backend support for searching artists or collections separately.
