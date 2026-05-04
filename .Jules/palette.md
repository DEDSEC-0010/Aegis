## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2024-05-04 - Dynamic Text Button States without ARIA Live Regions
**Learning:** The application uses dynamic text (e.g., "Processing...") within buttons to convey status, but these changes are not announced to screen readers because they lack ARIA live regions (`aria-live="polite"`).
**Action:** When adding or updating dynamic text states in interactive elements like buttons, ensure `aria-live="polite"` and appropriate `aria-busy` states are included so screen reader users are notified of state changes without interruption.
