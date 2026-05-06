# Django Feedback App

This project contains a Django web application for collecting website feedback.

## Setup

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Create the database tables before starting the server:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` to submit feedback.

## Admin

Create an admin user:

```bash
python manage.py createsuperuser
```

Open `http://127.0.0.1:8000/admin/` to view submitted feedback entries. The
feedback admin list shows the user's name, email, message, rating, and
submission time.

If submitting feedback shows `no such table: feedback_feedback`, run
`python manage.py migrate` and try again.
