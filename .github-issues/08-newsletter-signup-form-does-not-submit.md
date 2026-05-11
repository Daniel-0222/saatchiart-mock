### 描述

The newsletter signup form on the homepage does not submit. Entering an email and clicking "Subscribe" has no effect.

### 复现步骤

1. Go to the homepage (`/`)
2. Scroll down to the "Stay Inspired" newsletter section near the bottom
3. Enter an email address in the input field
4. Click the "Subscribe" button

### 期望行为

Submitting the form should either show a success message confirming the subscription, or display an appropriate feedback message. On the original Saatchi Art site, the newsletter signup provides confirmation after submission.

### 实际行为

The form action is `#`, so clicking Subscribe reloads the page or scrolls to top without any feedback. No data is sent anywhere. There is no backend endpoint to handle newsletter subscriptions.
