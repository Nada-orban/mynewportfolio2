# Put the backend online (PythonAnywhere free plan, about 20 minutes)

Replace `YOURNAME` with your PythonAnywhere username everywhere below.

## 1. Account and files

1. Go to https://www.pythonanywhere.com, click **Pricing & signup**, then **Create a Beginner account**.
2. Open the **Files** tab, click **Upload a file**, choose `portfolio-backend.zip`.
3. Open the **Consoles** tab, click **Bash**, and run these one at a time:

       unzip portfolio-backend.zip
       mkvirtualenv portfolio --python=python3.10
       pip install -r ~/backend/requirements.txt
       python -c "import secrets; print(secrets.token_urlsafe(50))" > ~/.django_secret
       cd ~/backend
       export DJANGO_SECRET_KEY="$(cat ~/.django_secret)"
       python manage.py migrate
       python manage.py loaddata projects
       python manage.py collectstatic --noinput
       python manage.py createsuperuser

## 2. Web app

1. Open the **Web** tab, click **Add a new web app**, **Next**, **Manual configuration**, **Python 3.10**.
2. Under **Virtualenv**, enter `/home/YOURNAME/.virtualenvs/portfolio`.
3. Under **Static files**, add URL `/static/` and directory `/home/YOURNAME/backend/staticfiles`.
4. Under **Security**, turn **Force HTTPS** on.
5. Click the **WSGI configuration file** link, delete everything, paste this, and click **Save**:

```python
import os
import sys
from pathlib import Path

USER = "YOURNAME"
SITE = "https://YOUR-LIVE-SITE"  # your portfolio address, no slash at the end

sys.path.insert(0, f"/home/{USER}/backend")
os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
os.environ["DJANGO_SECRET_KEY"] = Path(f"/home/{USER}/.django_secret").read_text().strip()
os.environ["DJANGO_ALLOWED_HOSTS"] = f"{USER}.pythonanywhere.com"
os.environ["CSRF_TRUSTED_ORIGINS"] = f"https://{USER}.pythonanywhere.com"
os.environ["CORS_ALLOWED_ORIGINS"] = SITE
os.environ["CLIENT_IP_HEADER"] = "HTTP_X_REAL_IP"

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
```

6. Go back to the **Web** tab and click the green **Reload** button.
7. Check `https://YOURNAME.pythonanywhere.com/api/projects/` shows your projects.

## 3. Connect the live site

Needs the frontend changes committed and pushed first (pushing may redeploy the site).

1. In Vercel, open the portfolio project, then **Settings**, **Environment Variables**.
2. Key: `NEXT_PUBLIC_API_URL`. Value: `https://YOURNAME.pythonanywhere.com`. Click **Save**.
3. Open **Deployments**, click the three dots on the latest one, then **Redeploy**.

## Keep it running

The free web app stops unless you renew it: log in about once a month and click the
extend button on the **Web** tab.
