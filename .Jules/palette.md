## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2024-07-04 - Dynamic Submit Buttons and Placeholder Inputs Accessibility
**Learning:** For submit buttons that dynamically change text based on loading state (e.g., "Initiate Research" to "Processing..."), screen readers may not announce the change unless `aria-live="polite"` and `aria-busy={isLoading}` are used. Also, inputs relying solely on placeholders need an explicit `aria-label` to be accessible to all assistive technologies.
**Action:** Always add `aria-live="polite"` and `aria-busy` to dynamic submit buttons, and `aria-label` to inputs lacking a visible `<label>`.
