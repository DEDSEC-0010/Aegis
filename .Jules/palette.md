## 2024-05-24 - Interactive Custom Components Need Keyboard Support
**Learning:** In React applications, custom components that act as buttons (like `div`s with `onClick` handlers) frequently miss native accessibility features, specifically keyboard support (Enter/Space to activate) and focusability, creating barriers for users navigating with keyboards or screen readers.
**Action:** Always add `role="button"`, `tabIndex={0}`, and an `onKeyDown` handler (listening for 'Enter' and ' ') to any non-button element that behaves like a button to ensure full keyboard accessibility.

## 2024-05-24 - Icon-Only Links Require ARIA Labels
**Learning:** Icon-only navigation links without visible text are often completely silent or announced unhelpfully (e.g., as raw SVG code or meaningless filenames) by screen readers, leading to confusing navigation.
**Action:** When wrapping SVGs in Next.js `<Link>` components or standard `<a>` tags for icon-only navigation, always add a descriptive `aria-label` to the link element and apply `aria-hidden="true"` to the inner `<svg>` element.

## 2024-05-24 - Next.js External Font Loading Impacts Performance and Accessibility
**Learning:** Loading fonts using external `<link>` tags in the Next.js `layout.tsx` `<head>` circumvents Next.js's built-in font optimization, potentially leading to flash of unstyled text (FOUT) and triggering Next.js build warnings.
**Action:** Always use the `next/font/google` module to load Google Fonts in Next.js applications to ensure automatic self-hosting, zero layout shift, and optimal performance.
