## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2024-05-24 - Dynamic Button Text Accessibility
**Learning:** When interactive elements like submit or download buttons change their text dynamically to indicate processing or loading states (e.g., from "Initiate Research" to "Processing..."), screen readers may not announce this change by default. This leaves visually impaired users without feedback on their action.
**Action:** Add the `aria-live="polite"` and `aria-busy={isLoading}` attributes to such buttons to ensure screen readers announce the state change smoothly without interrupting the user.
