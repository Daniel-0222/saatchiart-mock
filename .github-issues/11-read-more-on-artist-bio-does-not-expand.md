### 描述

On the artist profile page, clicking "Read more" below the artist's bio does not expand or reveal additional text.

### 复现步骤

1. Navigate to any artist profile page (e.g. `/artist/1`)
2. Read the bio paragraph below the artist header
3. Click the "Read more" button/link below the bio

### 期望行为

Clicking "Read more" should expand the bio section to show the full artist biography. On the original Saatchi Art site, long bios are truncated with a "Read more" toggle that reveals the complete text.

### 实际行为

The "Read more" button does nothing. It is a `<button>` element with no click handler. The full bio text is already displayed, making the button misleading and non-functional.
