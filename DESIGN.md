# EduFlex Design System

## Brand foundations
- Primary color: purple `#7c6ee0`
- Secondary accent: muted indigo violet
- Background: soft off-white with cool lavender undertone
- Typography: system sans-serif stack; bold headline emphasis with comfortable line length
- Visual language: clean cards, approachable forms, and clear status badges

## Layout and spacing
- Use generous gutters on cards and form sections to separate student actions from status content.
- Preserve natural rhythm with spacing that scales from small controls to larger content panels.
- Prefer accessible width constraints for text in logs and complaint summaries.

## Components
- Buttons: solid purple for primary actions, muted outline for secondary actions.
- Badges: high-contrast status indicators for repeated states like `Pending` and `Answered`.
- Cards: elevated surfaces with rounded corners and subtle shadows.
- Alerts: use distinct contextual states and dismissible controls for user feedback.

## Accessibility
- Ensure all text meets 4.5:1 contrast on their background.
- Keep forms simple with labels near inputs, consistent spacing, and clear error/success states.
- Avoid low-contrast gray text on tinted backgrounds.

## Page hierarchy
- Home page should connect students and teachers to their most important tasks quickly.
- Student dashboard should highlight complaint submission first, then history second.
- Teacher dashboard should separate pending load from answered history with clear status divisions.
- Public board should clearly show teacher answers while preserving student anonymity.

## Implementation note
The project currently uses Bootstrap 5 via CDN with inline styles in `base.html`. A stronger production-ready implementation should move design tokens into dedicated CSS and reduce reliance on inline overrides.
