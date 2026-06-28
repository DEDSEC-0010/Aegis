## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.
## 2024-06-28 - ARIA Live Regions on Dynamic Submit Buttons
**Learning:** Adding `aria-live="polite"` and `aria-busy={isLoading}` to interactive submit buttons is an effective pattern for announcing dynamic state changes (like "Processing...") without interrupting screen readers.
**Action:** Consistently apply these attributes to interactive form submission elements that display loading states across the application.
