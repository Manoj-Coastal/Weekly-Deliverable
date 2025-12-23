# Portfolio Project — Local setup

This project includes two parts: frontend (React) and backend (FastAPI + MySQL).

Quick start

1. Backend
   - cd backend
   - copy `.env.example` to `.env` and populate DATABASE_URL, SMTP_* variables and FRONTEND_URL (http://localhost:3000)
   - create mysql database and ensure the user in `DATABASE_URL` has privileges
   - install dependencies: `pip install -r requirements.txt`
   - run: `uvicorn main:app --reload`

2. Frontend
   - cd frontend
   - `npm install`
   - `npm start`

Notes
- Contact form in frontend POSTs to `http://localhost:8000/api/contact` and the backend will save the message and attempt to send an email to the address picked in `CONTACT_RECIPIENT` (default: manoakil12@gmail.com).
- Tailwind CSS is integrated. Use the theme toggle in the top-right to switch light/dark mode.
- Projects are seeded on first backend run; frontend fetches `/api/projects` if available.

Environment variables (backend)
- DATABASE_URL (e.g. mysql+pymysql://user:pass@localhost:3306/portfolio_db)
- SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS
- CONTACT_RECIPIENT (optional, default: manoakil12@gmail.com)
- FRONTEND_URL (optional, default http://localhost:3000)

If you'd like, I can run quick local checks (lint/build) and add more styles or tweak the UI colors to make the palette richer while preserving overall layout.