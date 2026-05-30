## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.
## 2024-05-30 - Add ARIA attributes to ResearchInput
**Learning:** Adding dynamic text changes to interactive elements like submit buttons ('Initiate Research' -> 'Processing...') requires the `aria-live="polite"` and `aria-busy={isLoading}` attributes to improve screen reader accessibility without interrupting the user.
**Action:** Always verify dynamic button states for accessibility.
