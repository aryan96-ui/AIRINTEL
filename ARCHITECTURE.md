# AIRINTEL Architecture

## High-Level Architecture

```
                     USERS
                       ↓
                  LOGIN PAGE
                       ↓
                SUPABASE AUTH
                       ↓
                USER ROLE / RBAC
                       ↓
            ┌──────────┼──────────┐
            ↓          ↓          ↓
          ADMIN     ANALYST     VIEWER
            └──────────┼──────────┘
                       ↓
                REACT FRONTEND
                       ↓
                 REST API / JSON
                       ↓
                 FASTAPI BACKEND
                       ↓
              ┌────────┴────────┐
              ↓                 ↓
           SUPABASE DB       ANALYTICS
          PostgreSQL         Python/ML
              ↑                 ↓
              └─────────────────┘
                       ↑
                DATA PIPELINE
                       ↑
              DATA COLLECTORS
                       ↑
            Permitted Data Sources
```

## Database Schema

### Core Tables

- **profiles** — User profiles (id, email, full_name, role, created_at)
- **airlines** — Airline info (id, name, code, logo_url)
- **airports** — Airport info (id, name, iata_code, city, state, lat, lon)
- **routes** — Route definitions (id, origin_airport_id, destination_airport_id)
- **fare_quotes** — Individual fare observations (route_id, airline_id, travel_date, advance_days, base_fare, taxes, total_fare, currency, source, collected_at)
- **airfare_index** — Calculated index values (date, route_id, index_value, base_period)
- **anomalies** — Detected anomalies (route_id, fare_quote_id, anomaly_score, severity, detected_at)
- **scrape_runs** — Collection run logs (source, started_at, completed_at, records_collected, status)

## API Contract

### Public APIs
- `GET /api/dashboard` — Dashboard summary
- `GET /api/index` — Airfare price index
- `GET /api/routes` — Route list
- `GET /api/routes/{route_id}` — Route details
- `GET /api/airlines` — Airlines list
- `GET /api/trends` — Price trends
- `GET /api/anomalies` — Anomaly list
- `GET /api/lead-time` — Lead-time analysis
- `GET /api/data-sources` — Collection status

### Admin APIs
- `POST /api/collection/run` — Trigger collection
- `GET /api/admin/users` — List users
- `POST /api/admin/users` — Create user
- `PATCH /api/admin/users/{id}` — Update user

## Index Methodology (Prototype)

- **Base Period**: Fixed reference period (index = 100)
- **Basket**: Fixed set of major domestic routes
- **Weights**: Route importance based on passenger volume
- **Formula**: `(Current Period Weighted Average / Base Period Weighted Average) × 100`
- **Granularity**: Daily, Weekly, Monthly

> This is a prototype methodology aligned to the problem statement, NOT the official government CPI formula.

## Folder Structure

```
AIRINTEL/
├── frontend/          # React + TypeScript + Vite
├── backend/           # Python FastAPI
├── data/
│   ├── raw/           # Raw collected data
│   ├── cleaned/       # Cleaned data
│   ├── sample/        # Demo/sample data
│   └── backtest/      # Backtest results
├── scripts/           # Utility scripts
├── tests/             # Test files
├── docs/              # Documentation
└── README.md
```
