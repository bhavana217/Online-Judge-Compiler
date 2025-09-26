# Online Judge Compiler

Minimal Online Judge (MVP) skeleton built with Django.

**Purpose:** educational demo to show an end-to-end submission flow (submit code, evaluate against testcases locally).
**Important:** This is a *development* demo only.

## What's included
- Django project `oj`
- Django app `judge` with models: Problem, TestCase, Submission
- minimal templates and views to create problems and submit solutions
- `runner.py` — a **local** evaluator for Python submissions (for demonstration).
- `requirements.txt` with recommended packages.

## Quickstart (local development)
1. Create a Python virtualenv and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Apply migrations:
   ```bash
   python manage.py migrate
   ```
4. Create a superuser to access the admin:
   ```bash
   python manage.py createsuperuser
   ```
5. Run the development server:
   ```bash
   python manage.py runserver
   ```
6. Visit `http://127.0.0.1:8000/` and `http://127.0.0.1:8000/admin/` to add Problems and TestCases.

