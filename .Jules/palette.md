## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2026-05-18 - ARIA Live Regions for Dynamic UI Text
**Learning:** When text changes dynamically inside interactive elements, such as submit buttons displaying 'Processing...' or download buttons displaying 'Generating...', standard screen readers may not announce the state change effectively, leaving visually impaired users unsure if their action succeeded or is in progress.
**Action:** Use `aria-live="polite"` on the button and optionally pair it with `aria-busy={isLoading}` to gracefully communicate dynamic text state changes without interrupting the user's current reading flow.
