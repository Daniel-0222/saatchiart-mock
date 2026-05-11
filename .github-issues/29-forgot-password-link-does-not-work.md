### 描述

The "Forgot password?" link on the login page points to `#` and does not provide any password reset functionality.

### 复现步骤

1. Navigate to the login page (`/account/login`)
2. Click the "Forgot password?" link

### 期望行为

Clicking "Forgot password?" should navigate to a password reset page where the user can enter their email address and receive instructions to reset their password. On the original Saatchi Art site, this initiates a standard password recovery flow.

### 实际行为

The link points to `#` and does nothing. There is no password reset page, no email sending mechanism, and no backend endpoint to handle password recovery.
