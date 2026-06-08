## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.
## 2025-06-08 - Accessible Loading States
**Learning:** Adding `aria-live` and `aria-busy` directly to dynamic submit buttons provides excellent, non-intrusive screen reader feedback for asynchronous tasks without breaking visual UI, ensuring "invisible" UX works out of the box.
**Action:** Consistently apply `aria-busy={isLoading}` to interactive components that trigger network requests to gracefully handle loading state announcements.
