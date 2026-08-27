"""AIRINTEL — FastAPI Backend

Real-Time Airfare Intelligence & Price Index Engine for India
SIH26056 | Ministry of Statistics & Programme Implementation
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

from .api import dashboard, index, routes_api, airlines, trends, anomalies, data_sources, admin

app = FastAPI(
    title="AIRINTEL API",
    description=(
        "Real-Time Airfare Intelligence & Price Index Engine for India. "
        "Prototype airfare price index API for MoSPI SIH26056."
    ),
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS — allow frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "http://localhost:3000",  # Alternative dev port
        "https://*.vercel.app",   # Production frontend
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all API routers
app.include_router(dashboard.router)
app.include_router(index.router)
app.include_router(routes_api.router)
app.include_router(airlines.router)
app.include_router(trends.router)
app.include_router(anomalies.router)
app.include_router(data_sources.router)
app.include_router(admin.router)


@app.get("/")
async def root():
    return {
        "name": "AIRINTEL API",
        "version": "0.1.0",
        "description": "Real-Time Airfare Intelligence & Price Index Engine for India",
        "docs": "/docs",
        "status": "running",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "0.1.0",
    }


@app.get("/api")
async def api_info():
    return {
        "message": "AIRINTEL API",
        "endpoints": {
            "dashboard": "/api/dashboard",
            "index": "/api/index",
            "routes": "/api/routes",
            "airlines": "/api/airlines",
            "trends": "/api/trends",
            "anomalies": "/api/anomalies",
            "lead_time": "/api/lead-time",
            "data_sources": "/api/data-sources",
            "admin_users": "/api/admin/users",
        },
    }
