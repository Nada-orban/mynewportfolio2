#!/usr/bin/env bash
# Render build step. Free services have no shell, so setup happens here.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput

# Seed once only, so later deploys keep admin edits.
python manage.py shell -c "
from django.core.management import call_command
from api.models import Project
if not Project.objects.exists():
    call_command('loaddata', 'projects')
"

# Create the admin once, from variables entered in the Render dashboard.
if [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  python manage.py createsuperuser --noinput || echo "Admin not created (it may already exist)"
fi
