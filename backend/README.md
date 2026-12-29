# Portfolio backend (Django)

Run from this folder.

First time:

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    .venv/bin/python manage.py migrate
    .venv/bin/python manage.py loaddata projects
    .venv/bin/python manage.py createsuperuser

`loaddata` overwrites admin edits to the seeded projects, so run it only once.

Start: `.venv/bin/python manage.py runserver 8011`, then open http://localhost:8011/admin/

Point the site at it with `NEXT_PUBLIC_API_URL=http://localhost:8011` in `../.env.local`.

Production needs `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`
and `CSRF_TRUSTED_ORIGINS`, a WSGI server, static file serving and a persistent database
(`DJANGO_DB_PATH`). The rate limit is per server process.
