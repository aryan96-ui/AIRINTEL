import { useEffect, useState } from "react";
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from "recharts";
import { fetchIndexSummary, fetchIndexData } from "../services/api";
import type { IndexSummary, IndexDataPoint } from "../types/api";

const SAMPLE_INDEX = [
  { date: "2025-01", route_code: "ALL", index_value: 100 },
  { date: "2025-02", route_code: "ALL", index_value: 105.23 },
  { date: "2025-03", route_code: "ALL", index_value: 112.45 },
  { date: "2025-04", route_code: "ALL", index_value: 117.42 },
];

export default function IndexPage() {
  const [summary, setSummary] = useState<IndexSummary | null>(null);
  const [data, setData] = useState<IndexDataPoint[]>(SAMPLE_INDEX);
  const [granularity, setGranularity] = useState<"daily" | "weekly" | "monthly">("daily");

  useEffect(() => {
    fetchIndexSummary().then(setSummary).catch(console.error);
    fetchIndexData(undefined, granularity).then((d) => setData(d.data || SAMPLE_INDEX)).catch(console.error);
  }, [granularity]);

  const s = summary || { current_index: 117.42, daily_change: 2.31, monthly_change: 8.73, base_period: "2025-01", route_count: 10 };

  const chartData = data.filter((d) => d.route_code === "ALL").map((d) => ({ date: d.date, "Overall Index": d.index_value }));

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Airfare Price Index</h1>
        <p className="text-sm text-gray-500 mt-1">Base Period: {s.base_period} = 100 • {s.route_count} routes in basket</p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="bg-white rounded-xl border p-6 shadow-sm">
          <p className="text-sm text-gray-500">Current Index</p>
          <p className="text-3xl font-bold text-airintel-600">{s.current_index.toFixed(2)}</p>
        </div>
        <div className="bg-white rounded-xl border p-6 shadow-sm">
          <p className="text-sm text-gray-500">Daily Change</p>
          <p className={`text-3xl font-bold ${s.daily_change >= 0 ? "text-red-600" : "text-green-600"}`}>
            {s.daily_change >= 0 ? "+" : ""}{s.daily_change.toFixed(2)}%
          </p>
        </div>
        <div className="bg-white rounded-xl border p-6 shadow-sm">
          <p className="text-sm text-gray-500">Monthly Change</p>
          <p className={`text-3xl font-bold ${s.monthly_change >= 0 ? "text-red-600" : "text-green-600"}`}>
            {s.monthly_change >= 0 ? "+" : ""}{s.monthly_change.toFixed(2)}%
          </p>
        </div>
        <div className="bg-white rounded-xl border p-6 shadow-sm">
          <p className="text-sm text-gray-500">Base Period</p>
          <p className="text-3xl font-bold text-gray-900">{s.base_period}</p>
        </div>
      </div>
      <div className="flex gap-2">
        {(["daily", "weekly", "monthly"] as const).map((g) => (
          <button key={g} onClick={() => setGranularity(g)}
            className={`px-4 py-2 rounded-lg text-sm font-medium ${granularity === g ? "bg-airintel-600 text-white" : "bg-white border text-gray-600 hover:bg-gray-50"}`}>
            {g.charAt(0).toUpperCase() + g.slice(1)}
          </button>
        ))}
      </div>
      <div className="bg-white rounded-xl border p-6 shadow-sm">
        <h2 className="text-lg font-semibold mb-4">Index Trend</h2>
        <ResponsiveContainer width="100%" height={400}>
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
            <XAxis dataKey="date" tick={{ fontSize: 11 }} />
            <YAxis domain={[85, 135]} tick={{ fontSize: 11 }} />
            <Tooltip />
            <Legend />
            <Line type="monotone" dataKey="Overall Index" stroke="#2563eb" strokeWidth={2} />
          </LineChart>
        </ResponsiveContainer>
      </div>
      <div className="bg-amber-50 border border-amber-200 rounded-xl p-6">
        <h3 className="font-semibold text-amber-900 mb-2">Prototype Methodology</h3>
        <p className="text-sm text-amber-800">
          This is our prototype airfare index methodology aligned to SIH26056. It uses a fixed basket of {s.route_count} major domestic routes with passenger-volume weights. This is NOT the official government CPI airfare formula.
        </p>
      </div>
    </div>
  );
}
