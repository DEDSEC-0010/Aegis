## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2026-05-16 - Ensure Loading States Announce Correctly
**Learning:** Adding dynamic text changes to an interactive element without considering screen readers can hide critical app state from accessibility tools.
**Action:** Always pair dynamic visual text updates on active components (e.g., button loading states) with `aria-live="polite"` and `aria-busy={isLoading}`.
