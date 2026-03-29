## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2024-05-24 - Dynamic Text Announcements
**Learning:** When buttons or interactive elements update their text to provide feedback (e.g., "Initiate Research" changing to "Processing...", or "Copy" changing to "Copied!"), this visual change is not automatically announced to screen readers, leaving visually impaired users unaware of the state change.
**Action:** Always add `aria-live="polite"` to interactive elements that feature dynamic text updates for loading states or success feedback, ensuring the screen reader announces the change without interrupting the user.
