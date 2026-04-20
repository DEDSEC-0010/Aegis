## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2024-05-24 - Dynamic Submit Button and Input Accessibility
**Learning:** Inputs that lack visible labels relying only on placeholders are not accessible to screen readers. In addition, submit buttons that dynamically change text (e.g., from 'Initiate Research' to 'Processing...') need to be announced gracefully without interrupting the user.
**Action:** Always add `aria-label` to inputs without associated `<label>` elements, and use `aria-live="polite"` with `aria-busy={isLoading}` on buttons with dynamic state text.
