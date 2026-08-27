# AIRINTEL — Real-Time Airfare Intelligence & Price Index Engine for India

> **SIH26056** | Ministry of Statistics & Programme Implementation (MoSPI)

AIRINTEL is a data intelligence platform that collects, cleans, normalizes, and analyzes airfare data from permitted sources to create a **prototype airfare price index** for India. It is NOT a flight booking website — it is a government analytics platform.

## Project Flow

```
Airline/OTA Data → Collection → Raw Fare Data → Cleaning → Normalization → Database → Index Engine → Analytics/ML → FastAPI → Dashboard
```

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React, TypeScript, Vite, Tailwind CSS, shadcn/ui, Recharts, Leaflet |
| Backend | Python, FastAPI, Pydantic |
| Database | Supabase, PostgreSQL, RLS |
| Data Processing | Python, Pandas, NumPy |
| ML/Analytics | scikit-learn (Isolation Forest) |
| Data Collection | Python, Playwright |
| Deployment | Vercel (frontend), Render (backend), Supabase (DB/Auth) |

## Quick Start

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

## Roles

| # | Role | Module |
|---|------|--------|
| 1 | Data Collection Engineer | `backend/app/collectors/` |
| 2 | Data Cleaning & Database Engineer | `backend/app/processing/`, `backend/app/database/` |
| 3 | Airfare Index Engineer | `backend/app/index_engine/` |
| 4 | Analytics & ML Engineer | `backend/app/analytics/` |
| 5 | Frontend / UI Engineer | `frontend/` |
| 6 | Backend & Integration Engineer | `backend/app/api/`, `backend/app/main.py` |
