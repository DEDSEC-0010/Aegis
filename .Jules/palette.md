## 2024-05-24 - [Sidebar Accessibility]
**Learning:** Standard `<a>` tags for internal routing in Next.js cause performance warnings and break client-side transitions. Icon-only SVG links without an `aria-label` violate a11y standards.
**Action:** Always use `<Link>` from `next/link` with descriptive `aria-label` attributes for icon-only navigation elements in this app.
