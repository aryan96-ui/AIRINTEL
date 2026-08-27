import { useEffect, useState } from "react";
import { TrendingUp, Map, AlertTriangle, BarChart3, FileText, Clock } from "lucide-react";
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from "recharts";
import StatCard from "../components/StatCard";
import { fetchDashboard, fetchIndexData } from "../services/api";
import type { DashboardResponse, IndexDataPoint } from "../types/api";

const SAMPLE_INDEX_DATA: IndexDataPoint[] = [
  { date: "2025-01", route_code: "ALL", index_value: 100 },
  { date: "2025-02", route_code: "ALL", index_value: 105.23 },
  { date: "2025-03", route_code: "ALL", index_value: 112.45 },
  { date: "2025-04", route_code: "ALL", index_value: 117.42 },
];

export default function Dashboard() {
  const [dashboard, setDashboard] = useState<DashboardResponse | null>(null);
  const [indexData, setIndexData] = useState<IndexDataPoint[]>(SAMPLE_INDEX_DATA);

  useEffect(() => {
    fetchDashboard().then(setDashboard).catch(console.error);
    fetchIndexData().then((d) => setIndexData(d.data || SAMPLE_INDEX_DATA)).catch(console.error);
  }, []);

  const d = dashboard || {
    airfare_index: 117.42, daily_change: 2.31, monthly_change: 8.73,
    active_routes: 10, anomalies_count: 7, total_fare_quotes: 4500,
    last_updated: new Date().toISOString(), status: "sample_data",
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-sm text-gray-500 mt-1">
          AIRINTEL Airfare Intelligence Overview
          <span className="ml-2 px-2 py-0.5 bg-yellow-100 text-yellow-800 text-xs rounded-full">Sample Data</span>
        </p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-4">
        <StatCard title="Airfare Index" value={d.airfare_index.toFixed(2)} icon={TrendingUp} description="Base: 100 (Jan 2025)" />
        <StatCard title="Daily Change" value={`${d.daily_change > 0 ? "+" : ""}${d.daily_change.toFixed(2)}%`} change={d.daily_change} icon={BarChart3} />
        <StatCard title="Monthly Change" value={`${d.monthly_change > 0 ? "+" : ""}${d.monthly_change.toFixed(2)}%`} change={d.monthly_change} icon={BarChart3} />
        <StatCard title="Active Routes" value={d.active_routes} icon={Map} />
        <StatCard title="Anomalies" value={d.anomalies_count} icon={AlertTriangle} description="Last 30 days" />
        <StatCard title="Total Observations" value={d.total_fare_quotes.toLocaleString()} icon={FileText} />
      </div>
      <div className="bg-white rounded-xl border border-gray-200 p-6 shadow-sm">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Airfare Price Index Trend</h2>
        <ResponsiveContainer width="100%" height={350}>
          <LineChart data={indexData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
            <XAxis dataKey="date" tick={{ fontSize: 12 }} />
            <YAxis domain={[90, 130]} tick={{ fontSize: 12 }} />
            <Tooltip />
            <Line type="monotone" dataKey="index_value" stroke="#2563eb" strokeWidth={2} dot={{ fill: "#2563eb", r: 4 }} name="Index Value" />
          </LineChart>
        </ResponsiveContainer>
      </div>
      <div className="bg-white rounded-xl border border-gray-200 p-6 shadow-sm">
        <h2 className="text-lg font-semibold text-gray-900 mb-3">About AIRINTEL</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-sm text-gray-600">
          <div>
            <h3 className="font-medium text-gray-900 mb-1">What is this?</h3>
            <p>A prototype airfare price index engine that collects, cleans, and analyzes airfare data from permitted sources across India.</p>
          </div>
          <div>
            <h3 className="font-medium text-gray-900 mb-1">SIH26056</h3>
            <p>Developed for the Ministry of Statistics & Programme Implementation (MoSPI) as part of Smart India Hackathon.</p>
          </div>
          <div>
            <h3 className="font-medium text-gray-900 mb-1">Last Updated</h3>
            <div className="flex items-center gap-1">
              <Clock className="w-4 h-4" />
              <span>{d.last_updated ? new Date(d.last_updated).toLocaleString() : "N/A"}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
