export interface DashboardResponse {
  airfare_index: number;
  daily_change: number;
  monthly_change: number;
  active_routes: number;
  anomalies_count: number;
  total_fare_quotes: number;
  last_updated: string;
  status: string;
}

export interface IndexSummary {
  current_index: number;
  daily_change: number;
  monthly_change: number;
  base_period: string;
  route_count: number;
}

export interface IndexDataPoint {
  date: string;
  route_code: string;
  index_value: number;
}

export interface Route {
  id: string;
  route_code: string;
  origin: { iata_code: string; city: string; name: string };
  destination: { iata_code: string; city: string; name: string };
  distance_km: number;
}

export interface RouteTrend {
  route_code: string;
  data_points: TrendDataPoint[];
}

export interface TrendDataPoint {
  date: string;
  avg_fare: number;
  min_fare: number;
  max_fare: number;
  observation_count: number;
}

export interface Airline {
  id: string;
  name: string;
  code: string;
  share: string;
}

export interface Anomaly {
  id: string;
  route_code: string;
  airline_code: string;
  travel_date: string;
  total_fare: number;
  expected_range: { min: number; max: number };
  anomaly_score: number;
  severity: "low" | "medium" | "high" | "critical";
  description: string;
  detected_at: string;
}

export interface LeadTimeBucket {
  bucket: string;
  avg_fare: number;
  min_fare: number;
  max_fare: number;
  observation_count: number;
}

export interface DataSource {
  source_name: string;
  type: string;
  status: string;
  last_run: string | null;
  records_collected: number;
  error_message: string | null;
  description: string;
  is_live: boolean;
}

export type UserRole = "admin" | "analyst" | "viewer";
