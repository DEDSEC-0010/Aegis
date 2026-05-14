## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2024-05-14 - Dynamic Submit Buttons Accessibility
**Learning:** When adding dynamic text changes (e.g., 'Processing...') to interactive elements like submit buttons, screen readers won't announce the state change by default. Using `aria-live="polite"` ensures the change is announced without interrupting the user, and `aria-busy={isLoading}` explicitly conveys that the element is in a loading state.
**Action:** Always add `aria-live="polite"` and `aria-busy={isLoading}` to submit buttons or other interactive elements that dynamically change text during asynchronous operations.
