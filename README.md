# EduFlex Complaints Portal (Django + Bootstrap)

A simple web app where **students** submit complaints and **teachers** respond to them.
Responses are visible to everyone, but the student's name is only ever visible to
logged-in teachers.

## Setup

```bash
cd eduflex
python -m venv venv
source venv/bin/activate        # venv\Scripts\activate on Windows
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # create an admin account
python manage.py runserver
```

Visit http://127.0.0.1:8000/

## Creating accounts

- **Students** can sign up themselves at `/student/signup/`.
- **Teachers** cannot self-register. Create them from the admin panel
  (`/admin/`) by adding a `User`, then adding a matching `Profile` with
  `role = teacher` for that user. This keeps teacher accounts controlled by
  the school admin, as in a real deployment.

## App structure

- `complaints/models.py` — `Profile` (student/teacher role), `Complaint`, `Response`
- `complaints/views.py` — home page, student/teacher auth, dashboards, complaint detail
- `complaints/templates/complaints/` — Bootstrap 5 templates (via CDN, no build step needed)

## Privacy rule

The student's name is attached to `Complaint.student`. It is only rendered in
templates when `can_see_names` is `True`, which the views only set for an
authenticated user whose `Profile.role == 'teacher'`. Everywhere else
(the public complaints board, and to other students) the student is shown as
"Anonymous".
