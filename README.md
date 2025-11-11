# Django Basic — Learning Project

This repository contains a small Django project used for learning the basics of Django development. It includes a single app (`employees`), SQLite database (default), a `templates/` folder, `static/` directory, and a simple setup suitable for Windows PowerShell development.

## What this project shows

- Project structure and apps
- Basic models, views, templates, and URL routing
- Static files and media organization
- How to run migrations and the development server

## Prerequisites

- Python 3.10+ (or compatible with the installed Django in `env/`)
- (Optional) A virtual environment. This repository already contains a `env/` folder (created with `python -m venv env`).

## Quick start (Windows PowerShell)

Open PowerShell in the project root (`d:\Learning_django\django basic`) and run:

```powershell
# Activate the provided virtual environment
.\env\Scripts\Activate.ps1

# Apply migrations (database is sqlite3 file db.sqlite3)
python manage.py migrate

# Create an admin/superuser when needed
python manage.py createsuperuser

# Run the development server
python manage.py runserver
```

Then open http://127.0.0.1:8000/ in your browser.

## Project layout (important files/folders)

- `manage.py` — Django CLI utility
- `db.sqlite3` — Default SQLite database (development)
- `mysite/` — Project settings, URL configuration, and WSGI/ASGI
- `employees/` — Example app containing models, views, templates, tests
- `templates/` — Project-level templates (e.g., `home.html`, `employees_detail.html`)
- `static/` — CSS and image assets
- `media/` — (if used) uploaded files
- `env/` — Python virtual environment provided with the workspace

## Working with the `employees` app

- Models are defined in `employees/models.py`.
- Views are in `employees/views.py` and URLs in `employees/urls.py`.
- Templates for the app can be found in `templates/`.

If you make model changes, run:

```powershell
python manage.py makemigrations
python manage.py migrate
```

## Running tests

To run the app tests (example):

```powershell
python manage.py test employees
```

## Common next steps / learning exercises

- Add new models and relationships (OneToMany, ManyToMany).
- Explore Django admin customization for `employees` models.
- Add forms and form handling (create/edit employee records).
- Implement file uploads (media) and show images in templates.
- Add authentication-protected views.
- Learn static file collection and deployment basics.

## Troubleshooting

- If `Activate.ps1` is blocked by PowerShell execution policy, set it temporarily (run PowerShell as Admin if needed):

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned -Force
```

- If packages are missing and there's no `requirements.txt`, you can export the environment with:

```powershell
pip freeze > requirements.txt
```

## Helpful resources

- Official Django docs: https://docs.djangoproject.com/
- Django tutorial (polls): https://docs.djangoproject.com/en/stable/intro/tutorial01/
- Real Python Django guides: https://realpython.com/tutorials/django/

---

Created while learning Django basics. Feel free to edit or expand this README with details specific to your learning notes, commands you used, or additional setup steps.
