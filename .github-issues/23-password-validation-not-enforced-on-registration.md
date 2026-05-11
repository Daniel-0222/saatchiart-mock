### 描述

The registration form has a "Confirm Password" field and a hint stating password must be at least 8 characters with an uppercase letter and a number, but neither validation is enforced.

### 复现步骤

1. Go to the registration page (`/account/register`)
2. Fill in first name, last name, and email
3. Enter a simple password like "a" in both password fields, or enter mismatching passwords
4. Accept terms and click "Create Account"

### 期望行为

The form should validate that:
- The password meets the stated requirements (8+ characters, one uppercase, one number)
- The password and confirm password fields match
If validation fails, an error message should be displayed and registration should not proceed.

### 实际行为

The backend does not validate password strength or check that the confirm password matches. Any non-empty password is accepted, including single-character passwords. The password hint is misleading since it suggests requirements that are never enforced.
