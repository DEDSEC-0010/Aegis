## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2024-05-24 - Dynamic Button Text Accessibility
**Learning:** When buttons update their text dynamically to indicate progress or status (e.g. changing from "Initiate Research" to "Processing..." or "Copy" to "✓ Copied!"), screen readers will not announce this change by default.
**Action:** Add `aria-live="polite"` to buttons that change text content to inform screen reader users of state changes (like success messages), and add `aria-busy={isLoading}` for elements that are in an active loading state.
