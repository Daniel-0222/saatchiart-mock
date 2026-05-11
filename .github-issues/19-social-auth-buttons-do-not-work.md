### 描述

The social authentication buttons (Google, Facebook) on the login and registration pages do not function. Clicking them has no effect.

### 复现步骤

1. Navigate to the login page (`/account/login`)
2. Click "Continue with Google"
3. Observe the result
4. Click "Continue with Facebook"
5. Observe the result
6. Repeat on the registration page (`/account/register`)

### 期望行为

Clicking a social auth button should initiate the OAuth flow for that provider (redirecting to Google/Facebook for authentication), or at minimum display a message indicating the feature is not yet available.

### 实际行为

The social auth buttons are plain `<button>` elements with no action handlers. Clicking them does absolutely nothing - no redirect, no error message, no feedback of any kind.
