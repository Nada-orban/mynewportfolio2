# This project

General rules (owner, reply style, secrets, multi-agent work) are in `~/.claude/CLAUDE.md`.

Personal portfolio site: Next.js 13.4 (pages router in `src/pages/`), React 18, MUI, styled-components. Git repo, branch `master`.

- `Components/` (top level): page sections. `data.js`: site data. `public/`: images and CV.
- `npm run dev`: http://localhost:3000
- `npm run build`: run before finishing a change.
- `backend/`: Django API (`GET /api/projects/`, `POST /api/contact/`, `/admin/`). Run with `backend/.venv/bin/python backend/manage.py runserver 8011`; test with `... manage.py test api`.
- The site uses the API only when `NEXT_PUBLIC_API_URL` is set; otherwise `data.js` and Formspree.
