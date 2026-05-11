### 描述

The "Sign Out" link in the account profile sidebar does not actually log the user out. It navigates to the login page but the session remains active.

### 复现步骤

1. Log in with valid credentials
2. Go to the profile page (`/account/profile`)
3. Click "Sign Out" in the sidebar navigation
4. After being taken to the login page, navigate back to `/account/profile`

### 期望行为

Clicking "Sign Out" should clear the user's session and log them out. After signing out, visiting the profile page should show the default (non-logged-in) state, and the user should need to re-authenticate to access their account.

### 实际行为

"Sign Out" simply links to the login page (`/account/login`) without clearing the session. The user remains logged in. There is no `/account/logout` endpoint to handle session termination.
