import axios from "axios";
import type {
  DashboardResponse,
  IndexSummary,
  IndexDataPoint,
  Route,
  RouteTrend,
  Airline,
  Anomaly,
  LeadTimeBucket,
  DataSource,
} from "../types/api";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL as string || "http://localhost:8000",
  headers: { "Content-Type": "application/json" },
});

export const fetchDashboard = async (): Promise<DashboardResponse> => {
  const { data } = await api.get("/api/dashboard");
  return data;
};

export const fetchIndexSummary = async (): Promise<IndexSummary> => {
  const { data } = await api.get("/api/index/summary");
  return data;
};

export const fetchIndexData = async (
  routeCode?: string,
  granularity = "daily"
): Promise<{ data: IndexDataPoint[]; current_index: number }> => {
  const params = new URLSearchParams();
  if (routeCode) params.set("route_code", routeCode);
  params.set("granularity", granularity);
  const { data } = await api.get(`/api/index?${params}`);
  return data;
};

export const fetchRoutes = async (): Promise<Route[]> => {
  const { data } = await api.get("/api/routes");
  return data.routes;
};

export const fetchTrends = async (
  routeCode?: string,
  days = 30
): Promise<RouteTrend[]> => {
  const params = new URLSearchParams();
  if (routeCode) params.set("route_code", routeCode);
  params.set("days", String(days));
  const { data } = await api.get(`/api/trends?${params}`);
  return data.routes;
};

export const fetchAirlines = async (): Promise<Airline[]> => {
  const { data } = await api.get("/api/airlines");
  return data.airlines;
};

export const fetchAnomalies = async (
  severity?: string
): Promise<Anomaly[]> => {
  const params = severity ? `?severity=${severity}` : "";
  const { data } = await api.get(`/api/anomalies${params}`);
  return data.anomalies;
};

export const fetchLeadTime = async (
  routeCode?: string
): Promise<LeadTimeBucket[]> => {
  const params = routeCode ? `?route_code=${routeCode}` : "";
  const { data } = await api.get(`/api/lead-time${params}`);
  return data.buckets;
};

export const fetchDataSources = async (): Promise<DataSource[]> => {
  const { data } = await api.get("/api/data-sources");
  return data.sources;
};
