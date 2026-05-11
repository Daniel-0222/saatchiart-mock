### 描述

The "Follow" and "Message" buttons on artist profile pages do not work. Clicking either button produces no result.

### 复现步骤

1. Navigate to any artist profile page (e.g. `/artist/1`)
2. Click the "Follow" button
3. Observe whether the button state changes or any action occurs
4. Click the "Message" button
5. Observe the result

### 期望行为

- "Follow" should toggle the follow state (changing to "Following" with a different visual style) and update the follower count. On the original Saatchi Art site, following an artist saves them to your list and lets you receive updates about new works.
- "Message" should open a messaging interface or contact form to communicate with the artist.

### 实际行为

Neither button does anything. They are plain `<button>` elements with no event handlers, no form actions, and no backend endpoints to support following or messaging.
