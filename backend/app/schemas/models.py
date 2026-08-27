from pydantic import BaseModel, Field
from typing import Optional
from datetime import date, datetime
from enum import Enum


class UserRole(str, Enum):
    ADMIN = "admin"
    ANALYST = "analyst"
    VIEWER = "viewer"


class CollectionStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class AnomalySeverity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


# ============================================
# Profile Schemas
# ============================================

class Profile(BaseModel):
    id: str
    email: str
    full_name: str
    role: UserRole
    created_at: datetime


class ProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    role: Optional[UserRole] = None


# ============================================
# Reference Schemas
# ============================================

class Airline(BaseModel):
    id: str
    name: str
    code: str
    logo_url: Optional[str] = None


class Airport(BaseModel):
    id: str
    name: str
    iata_code: str
    city: str
    state: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class Route(BaseModel):
    id: str
    origin_airport_id: str
    destination_airport_id: str
    route_code: str
    distance_km: Optional[int] = None
    origin: Optional[Airport] = None
    destination: Optional[Airport] = None


# ============================================
# Fare Quote Schemas
# ============================================

class FareQuote(BaseModel):
    id: str
    route_id: str
    airline_id: str
    travel_date: date
    advance_days: int
    base_fare: float
    taxes: float
    total_fare: float
    currency: str
    source: str
    collected_at: datetime
    airline: Optional[Airline] = None
    route: Optional[Route] = None


class FareQuoteCreate(BaseModel):
    route_id: str
    airline_id: str
    travel_date: date
    advance_days: int
    base_fare: float = Field(ge=0)
    taxes: float = Field(ge=0, default=0)
    total_fare: float = Field(ge=0)
    currency: str = "INR"
    source: str


# ============================================
# Index Schemas
# ============================================

class AirfareIndexValue(BaseModel):
    id: str
    date: date
    route_id: str
    index_value: float
    base_period: str
    granularity: str
    route: Optional[Route] = None


class IndexSummary(BaseModel):
    current_index: float
    daily_change: float
    monthly_change: float
    base_period: str
    route_count: int


class IndexHistory(BaseModel):
    date: date
    index_value: float
    route_id: Optional[str] = None


# ============================================
# Anomaly Schemas
# ============================================

class Anomaly(BaseModel):
    id: str
    route_id: str
    fare_quote_id: str
    anomaly_score: float
    severity: AnomalySeverity
    description: Optional[str] = None
    detected_at: datetime
    fare_quote: Optional[FareQuote] = None
    route: Optional[Route] = None


# ============================================
# Scrape Run Schemas
# ============================================

class ScrapeRun(BaseModel):
    id: str
    source: str
    started_at: datetime
    completed_at: Optional[datetime] = None
    records_collected: int = 0
    status: CollectionStatus
    error_message: Optional[str] = None


# ============================================
# Dashboard Schemas
# ============================================

class DashboardResponse(BaseModel):
    airfare_index: float = 100.0
    daily_change: float = 0.0
    monthly_change: float = 0.0
    active_routes: int = 0
    anomalies_count: int = 0
    total_fare_quotes: int = 0
    last_updated: Optional[datetime] = None


# ============================================
# Trend Schemas
# ============================================

class TrendDataPoint(BaseModel):
    date: date
    avg_fare: float
    min_fare: float
    max_fare: float
    observation_count: int


class RouteTrend(BaseModel):
    route_code: str
    data_points: list[TrendDataPoint]


# ============================================
# Lead Time Schemas
# ============================================

class LeadTimeBucket(BaseModel):
    bucket: str  # e.g., "T+1", "T+7", "T+15", "T+30", "T+45"
    avg_fare: float
    observation_count: int


class LeadTimeAnalysis(BaseModel):
    route_code: str
    airline_code: Optional[str] = None
    buckets: list[LeadTimeBucket]


# ============================================
# Data Source Schemas
# ============================================

class DataSourceStatus(BaseModel):
    source_name: str
    status: CollectionStatus
    last_run: Optional[datetime] = None
    records_collected: int = 0
    error_message: Optional[str] = None
