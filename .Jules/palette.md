## 2024-05-24 - Task List Keyboard Accessibility
**Learning:** When using `div` elements for interactive items (like the task list items in this app), they natively lack keyboard focus and interaction events. While adding `onClick` makes them work for mouse users, keyboard users are left out. We must explicitly add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler to simulate native button accessibility. In addition, providing a clear `:focus-visible` state is crucial for visual feedback during keyboard navigation.
**Action:** Always ensure that custom interactive components (non-native buttons/links) implement full keyboard event handlers (`Enter`/`Space`) and explicit visual focus states alongside standard ARIA roles.

## 2026-05-17 - ResearchInput Component Screen Reader Support
**Learning:** In Next.js components where visual layout precludes explicit HTML `<label>` tags, screen reader users miss context for text inputs. Also, dynamic text changes on submit buttons (e.g. 'Processing...') need ARIA attributes to announce state changes.
**Action:** Add `aria-label` to inputs missing visual labels. For dynamic submit buttons, implement `aria-live="polite"` and `aria-busy={isLoading}` to gracefully communicate status changes without interrupting the user.
