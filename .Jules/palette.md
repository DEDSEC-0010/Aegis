## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2024-05-25 - Dynamic Button Text Accessibility
**Learning:** When buttons change their text dynamically to indicate loading or success states (like "Initiate Research" -> "Processing...", or "📋 Copy" -> "✓ Copied!"), screen readers may not automatically announce the change, leaving visually impaired users unaware of the state update.
**Action:** Always add `aria-live="polite"` to buttons with dynamic text content so screen readers announce the state change without interrupting the user.
