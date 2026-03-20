## 2026-03-20 - Next.js Icon Link Accessibility
**Learning:** When creating icon-only Next.js `<Link>` components that wrap SVGs, always add an explicit `aria-label` to the `<Link>` and `aria-hidden="true"` to the inner `<svg>` element to ensure proper screen reader accessibility.
**Action:** Remember to use this pattern instead of plain <a> tags without aria attributes for internal routing.
