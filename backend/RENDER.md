# Put the backend online with Render (about 20 minutes)

Render reads `render.yaml` from GitHub, so that file and `backend/` must be pushed first.

## 1. Database (Neon)

Render's free database is deleted after about 30 days, so use Neon.

1. Go to https://neon.tech, sign up, and create a project (pick a US region).
2. Click **Connect** and copy the connection string (starts with `postgresql://`).

## 2. Web service (Render)

1. Go to https://render.com and sign in with GitHub.
2. Click **New**, then **Blueprint**, and choose the `mynewportfolio2` repository and the branch you pushed.
3. Fill in the values it asks for:

| Key | Value |
|---|---|
| `DATABASE_URL` | the Neon connection string |
| `CORS_ALLOWED_ORIGINS` | your live site address, e.g. `https://example.com`, no slash at the end |
| `DJANGO_SUPERUSER_USERNAME` | the admin username you want |
| `DJANGO_SUPERUSER_EMAIL` | your email |
| `DJANGO_SUPERUSER_PASSWORD` | a new strong password |

4. Click **Apply** and wait for **Live**.
5. Open `https://<your-service>.onrender.com/api/projects/`, then `/admin/` and sign in.
6. Under **Environment**, delete `DJANGO_SUPERUSER_PASSWORD` and save.

## 3. Connect the live site

Needs the frontend changes committed and pushed (pushing may redeploy the site).

1. In Vercel: portfolio project, **Settings**, **Environment Variables**.
2. Key `NEXT_PUBLIC_API_URL`, value `https://<your-service>.onrender.com`. **Save**.
3. **Deployments**, three dots on the latest one, **Redeploy**.

## Free plan limits

- The service sleeps after 15 minutes without visitors and takes about a minute to wake.
  The site shows `data.js` projects meanwhile, but a contact message sent then waits that long.
