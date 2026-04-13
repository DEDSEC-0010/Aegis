## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2026-04-13 - Dynamic Button Accessibility
**Learning:** When submit buttons have dynamically changing text indicating state (e.g., 'Processing...'), screen readers might not immediately announce these crucial changes. By adding `aria-live="polite"` and tying `aria-busy` to the loading state, we create a non-interruptive but reliable way to notify visually impaired users that an async action is actively running.
**Action:** Add `aria-live="polite"` and `aria-busy={isLoading}` to any interactive element with dynamic text that signals active backend processing.
