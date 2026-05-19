## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.
>>
## 2024-05-25 - Dynamic Text Announcements
**Learning:** When interactive elements like buttons dynamically change their text content (e.g., a Submit button changing to "Processing...", or a Copy button changing to "Copied!"), screen reader users are not automatically notified. The element must have `aria-live="polite"` applied directly to it, so these text mutations are announced without interrupting the user. If the state indicates a loading process, combining it with `aria-busy={true}` is even more effective.
**Action:** Always add `aria-live="polite"` to buttons or status elements that will mutate their text content asynchronously.
