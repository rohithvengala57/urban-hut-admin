# UrbanHut Admin Dashboard

Standalone admin frontend for the [UrbanHut](https://github.com/rohithvengala57/UrbanHut) platform. Built with React 19, Vite, TailwindCSS, Recharts, and React Query.

## Pages

| Route | Description |
|---|---|
| `/` | Executive overview — KPIs, growth charts, recent signups/listings |
| `/analytics` | Multi-tab: Funnels, Retention, Search, Trust, Households |
| `/users` | User list with role, status, and trust-score filtering |
| `/listings` | Listing management with status, location, and metrics |
| `/interests` | Match requests with compatibility scores |
| `/messages` | Message thread viewer |
| `/households` | Household entity management |
| `/community` | Post/contributor analytics by city |
| `/services` | Marketplace provider and booking metrics |
| `/investor` | MRR, ARPU, conversion funnel, geographic expansion |
| `/reports` | Moderation queue and risk signals |

## Setup

```bash
npm install
cp .env.example .env.local   # set VITE_API_BASE_URL
npm run dev
```

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `VITE_API_BASE_URL` | `http://localhost:8000/api/v1` | UrbanHut backend API base URL |

## Architecture

- **Framework:** React 19 + Vite
- **Styling:** TailwindCSS
- **Charts:** Recharts
- **Data fetching:** Axios + custom hooks
- **State:** Zustand (global), React local state
- **Routing:** React Router v7

All data is sourced from the UrbanHut backend via its `/api/v1/admin/*` endpoints.

## Dev

```bash
npm run dev      # start dev server
npm run build    # production build
npm run preview  # preview production build
npm run lint     # ESLint
```
