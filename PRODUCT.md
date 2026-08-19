# EduFlex Complaints Portal

## Register
- product

## What is this?
EduFlex is a Django-based complaints portal for a school environment where students can submit complaints, teachers can review and respond, and the community can browse answered issues.

## Users
- Students: submit complaints, view their own complaint history and responses.
- Teachers: log in to review pending complaints, respond to them, and manage answered cases.
- Public visitors: browse the board of answered complaints, with student names hidden unless the viewer is an authenticated teacher.

## Product goals
- Make it easy for students to submit complaints and track their status.
- Give teachers a simple workflow for answering complaints and keeping responses visible.
- Balance transparency with student privacy by anonymizing names in public views.

## Key surfaces
- Home page
- Public complaints board
- Student signup and login
- Student dashboard with complaint submission and history
- Teacher login and dashboard with pending/answered complaints
- Complaint detail / response editor

## Current implementation
- Django 5 server-rendered web app
- Bootstrap 5 via CDN
- Custom inline theming in `complaints/templates/complaints/base.html`
- Existing model/views/forms flow for `Profile`, `Complaint`, and `Response`

## Existing brand and design signals
- Primary accent: purple `#7c6ee0`
- Background: soft lavender `#f6f5fb`
- UI uses cards with rounded corners and soft shadows
- Buttons and badges are currently built on Bootstrap utilities with a custom purple accent

## Constraints and opportunities
- The current UI is functional but relies on inline base styles and Bootstrap defaults.
- There is an opportunity to extract a cohesive design system for buttons, cards, badges, and form states.
- A more intentional visual hierarchy would improve clarity for students and teachers.

## Next steps
- Document the current visual system in `DESIGN.md`.
- Extract inline brand tokens and standalone CSS for reuse.
- Improve the student and teacher dashboard hierarchy and accessibility.
- Add stronger affordances for complaint status, anonymity, and teacher response flow.
