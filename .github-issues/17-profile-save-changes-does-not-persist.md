### 描述

The Account Settings profile form (first name, last name, email, phone, country) does not save changes when the "Save Changes" button is clicked.

### 复现步骤

1. Log in to an account or navigate to `/account/profile`
2. Modify any field (e.g. change the phone number or first name)
3. Click "Save Changes"
4. Refresh the page

### 期望行为

Clicking "Save Changes" should persist the updated profile information to the database. After refreshing the page, the changes should still be visible. A success message should confirm the update.

### 实际行为

The form submits via POST but there is no route handler that processes profile updates. The `/account/profile` route only supports GET requests, so submitting the form results in a method-not-allowed error or the changes are simply lost.
