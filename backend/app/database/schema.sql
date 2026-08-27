-- AIRINTEL Database Schema
-- PostgreSQL / Supabase

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ============================================
-- ENUM TYPES
-- ============================================

CREATE TYPE user_role AS ENUM ('admin', 'analyst', 'viewer');
CREATE TYPE collection_status AS ENUM ('pending', 'running', 'completed', 'failed');
CREATE TYPE anomaly_severity AS ENUM ('low', 'medium', 'high', 'critical');

-- ============================================
-- TABLES
-- ============================================

-- User profiles (extends Supabase auth.users)
CREATE TABLE profiles (
    id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    email TEXT NOT NULL,
    full_name TEXT NOT NULL DEFAULT '',
    role user_role NOT NULL DEFAULT 'viewer',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Airlines
CREATE TABLE airlines (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    code TEXT NOT NULL UNIQUE,
    logo_url TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Airports
CREATE TABLE airports (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    iata_code TEXT NOT NULL UNIQUE,
    city TEXT NOT NULL,
    state TEXT,
    latitude DECIMAL(10, 7),
    longitude DECIMAL(10, 7),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Routes
CREATE TABLE routes (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    origin_airport_id UUID NOT NULL REFERENCES airports(id),
    destination_airport_id UUID NOT NULL REFERENCES airports(id),
    route_code TEXT NOT NULL UNIQUE,  -- e.g., "DEL-BOM"
    distance_km INTEGER,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE(origin_airport_id, destination_airport_id)
);

-- Fare quotes (individual observations)
CREATE TABLE fare_quotes (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    route_id UUID NOT NULL REFERENCES routes(id),
    airline_id UUID NOT NULL REFERENCES airlines(id),
    travel_date DATE NOT NULL,
    advance_days INTEGER NOT NULL,  -- days before travel
    base_fare DECIMAL(10, 2) NOT NULL,
    taxes DECIMAL(10, 2) NOT NULL DEFAULT 0,
    total_fare DECIMAL(10, 2) NOT NULL,
    currency TEXT NOT NULL DEFAULT 'INR',
    source TEXT NOT NULL,  -- e.g., "sample_data", " airline_portal"
    collected_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Airfare index values
CREATE TABLE airfare_index (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    date DATE NOT NULL,
    route_id UUID NOT NULL REFERENCES routes(id),
    index_value DECIMAL(10, 4) NOT NULL,
    base_period TEXT NOT NULL,  -- e.g., "2025-01"
    granularity TEXT NOT NULL DEFAULT 'daily',  -- daily, weekly, monthly
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE(date, route_id, granularity)
);

-- Anomalies
CREATE TABLE anomalies (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    route_id UUID NOT NULL REFERENCES routes(id),
    fare_quote_id UUID NOT NULL REFERENCES fare_quotes(id),
    anomaly_score DECIMAL(10, 6) NOT NULL,
    severity anomaly_severity NOT NULL DEFAULT 'low',
    description TEXT,
    detected_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Scrape run logs
CREATE TABLE scrape_runs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    source TEXT NOT NULL,
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    completed_at TIMESTAMPTZ,
    records_collected INTEGER DEFAULT 0,
    status collection_status NOT NULL DEFAULT 'pending',
    error_message TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- ============================================
-- INDEXES
-- ============================================

CREATE INDEX idx_fare_quotes_route ON fare_quotes(route_id);
CREATE INDEX idx_fare_quotes_airline ON fare_quotes(airline_id);
CREATE INDEX idx_fare_quotes_travel_date ON fare_quotes(travel_date);
CREATE INDEX idx_fare_quotes_collected_at ON fare_quotes(collected_at);
CREATE INDEX idx_airfare_index_date ON airfare_index(date);
CREATE INDEX idx_airfare_index_route ON airfare_index(route_id);
CREATE INDEX idx_anomalies_route ON anomalies(route_id);
CREATE INDEX idx_anomalies_detected_at ON anomalies(detected_at);
CREATE INDEX idx_scrape_runs_status ON scrape_runs(status);

-- ============================================
-- ROW LEVEL SECURITY (RLS)
-- ============================================

ALTER TABLE profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE fare_quotes ENABLE ROW LEVEL SECURITY;
ALTER TABLE airfare_index ENABLE ROW LEVEL SECURITY;
ALTER TABLE anomalies ENABLE ROW LEVEL SECURITY;
ALTER TABLE scrape_runs ENABLE ROW LEVEL SECURITY;

-- Everyone can read public reference data
ALTER TABLE airlines ENABLE ROW LEVEL SECURITY;
ALTER TABLE airports ENABLE ROW LEVEL SECURITY;
ALTER TABLE routes ENABLE ROW LEVEL SECURITY;

-- Profiles: users can read their own, admins can read all
CREATE POLICY "Users can read own profile" ON profiles
    FOR SELECT USING (auth.uid() = id);

CREATE POLICY "Admins can read all profiles" ON profiles
    FOR SELECT USING (
        EXISTS (SELECT 1 FROM profiles WHERE id = auth.uid() AND role = 'admin')
    );

-- Fare quotes: all authenticated users can read
CREATE POLICY "Authenticated users can read fare_quotes" ON fare_quotes
    FOR SELECT USING (auth.role() = 'authenticated');

-- Index: all authenticated users can read
CREATE POLICY "Authenticated users can read index" ON airfare_index
    FOR SELECT USING (auth.role() = 'authenticated');

-- Anomalies: all authenticated users can read
CREATE POLICY "Authenticated users can read anomalies" ON anomalies
    FOR SELECT USING (auth.role() = 'authenticated');

-- Reference data: everyone authenticated can read
CREATE POLICY "Authenticated can read airlines" ON airlines
    FOR SELECT USING (auth.role() = 'authenticated');

CREATE POLICY "Authenticated can read airports" ON airports
    FOR SELECT USING (auth.role() = 'authenticated');

CREATE POLICY "Authenticated can read routes" ON routes
    FOR SELECT USING (auth.role() = 'authenticated');
