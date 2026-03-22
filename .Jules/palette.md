## 2024-03-22 - Accessible Icon-Only Next.js Links
**Learning:** Icon-only Next.js `<Link>` components that wrap SVGs need explicit labels, and the SVGs themselves must be hidden from screen readers to prevent redundant or confusing announcements.
**Action:** Always add an explicit `aria-label` to the `<Link>` and `aria-hidden="true"` to the inner `<svg>` element to ensure proper screen reader accessibility.
