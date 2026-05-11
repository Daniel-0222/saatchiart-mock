### 描述

On the artist profile page, the "Collections" and "About" tabs do not navigate or switch content. Only the "Artworks" tab appears active.

### 复现步骤

1. Navigate to any artist profile page (e.g. `/artist/1`)
2. Locate the tabs below the bio: "Artworks", "Collections", "About"
3. Click on "Collections"
4. Click on "About"

### 期望行为

Clicking "Collections" should show the artist's collections. Clicking "About" should show a more detailed artist biography, exhibitions, education, etc. On the original Saatchi Art site, artist profiles have multiple content tabs.

### 实际行为

Both "Collections" and "About" tabs link to `#` and do nothing when clicked. The page always displays the artworks grid regardless of which tab is selected.
