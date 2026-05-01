# UrbanHut Admin Backend

Separate FastAPI backend for the UrbanHut admin application.

## Features

- Admin-only token auth middleware
- In-memory IP/path rate limiting
- CORS config for admin frontend
- Analytics endpoints for overview, users, listings, engagement, funnels, revenue, and geography
- Admin management endpoints for users, listings, households, interests, messages, and reports
- Best-effort audit logging for admin write actions

## Run

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8001
```

## API

- `GET /health`
- `GET /api/v1/analytics/*`
- `GET /api/v1/admin/*`
- `POST /api/v1/admin/users/{user_id}/suspend`
- `POST /api/v1/admin/users/{user_id}/verify`
- `POST /api/v1/admin/listings/{listing_id}/approve`
- `POST /api/v1/admin/listings/{listing_id}/flag`

Authorization header required for all `/api/v1/*` routes:

```http
Authorization: Bearer <ADMIN_API_TOKEN>
```

## Notes

This service assumes access to the main UrbanHut database schema. Some tables (`subscriptions`, `moderation_reports`, `admin_audit_logs`) may require migration alignment in the primary database.
