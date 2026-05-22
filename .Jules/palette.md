## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2026-05-22 - Dynamic Text Accessibility
**Learning:** When adding dynamic text changes (e.g., 'Processing...') to interactive elements like submit buttons, screen readers won't automatically announce the change, leaving visually impaired users unsure if their action registered. Adding  and  attributes solves this elegantly.
**Action:** Always add  and  to buttons whose text content changes dynamically during asynchronous operations.

## 2024-05-24 - Dynamic Text Accessibility
**Learning:** When adding dynamic text changes (e.g., 'Processing...') to interactive elements like submit buttons, screen readers won't automatically announce the change, leaving visually impaired users unsure if their action registered. Adding `aria-live="polite"` and `aria-busy={isLoading}` attributes solves this elegantly.
**Action:** Always add `aria-live="polite"` and `aria-busy={isLoading}` to buttons whose text content changes dynamically during asynchronous operations.
