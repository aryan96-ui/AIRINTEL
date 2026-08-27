import { useEffect, useState } from "react";
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from "recharts";
import { fetchTrends, fetchLeadTime } from "../services/api";
import type { RouteTrend, LeadTimeBucket } from "../types/api";

const SAMPLE_LEAD_TIME: LeadTimeBucket[] = [
  { bucket: "T+1", avg_fare: 6200, min_fare: 4500, max_fare: 8900, observation_count: 150 },
  { bucket: "T+7", avg_fare: 5400, min_fare: 3800, max_fare: 7500, observation_count: 200 },
  { bucket: "T+15", avg_fare: 4800, min_fare: 3200, max_fare: 6800, observation_count: 180 },
  { bucket: "T+30", avg_fare: 4300, min_fare: 2900, max_fare: 6200, observation_count: 160 },
  { bucket: "T+45", avg_fare: 4100, min_fare: 2800, max_fare: 5900, observation_count: 120 },
];

export default function Analytics() {
  const [leadTime, setLeadTime] = useState<LeadTimeBucket[]>(SAMPLE_LEAD_TIME);
  const [trends, setTrends] = useState<RouteTrend[]>([]);

  useEffect(() => {
    fetchLeadTime().then(setLeadTime).catch(console.error);
    fetchTrends().then(setTrends).catch(console.error);
  }, []);

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Analytics</h1>
        <p className="text-sm text-gray-500 mt-1">Lead-time analysis, price trends, and route comparisons</p>
      </div>
      <div className="bg-white rounded-xl border p-6 shadow-sm">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Lead-Time Analysis (Fare vs. Advance Booking)</h2>
        <p className="text-sm text-gray-500 mb-4">How airfare changes based on how far in advance you book</p>
        <ResponsiveContainer width="100%" height={350}>
          <BarChart data={leadTime}>
            <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
            <XAxis dataKey="bucket" />
            <YAxis tickFormatter={(v) => `₹${(v / 1000).toFixed(0)}k`} />
            <Tooltip formatter={(v: number) => `₹${v.toLocaleString()}`} />
            <Legend />
            <Bar dataKey="avg_fare" fill="#2563eb" name="Average Fare" radius={[4, 4, 0, 0]} />
            <Bar dataKey="min_fare" fill="#10b981" name="Min Fare" radius={[4, 4, 0, 0]} />
            <Bar dataKey="max_fare" fill="#ef4444" name="Max Fare" radius={[4, 4, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
      {trends.length > 0 && (
        <div className="bg-white rounded-xl border p-6 shadow-sm">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Route Price Trends</h2>
          <ResponsiveContainer width="100%" height={350}>
            <BarChart data={trends.map((t) => ({ route: t.route_code, avg: t.data_points[t.data_points.length - 1]?.avg_fare || 0 }))}>
              <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
              <XAxis dataKey="route" />
              <YAxis tickFormatter={(v) => `₹${(v / 1000).toFixed(0)}k`} />
              <Tooltip formatter={(v: number) => `₹${v.toLocaleString()}`} />
              <Bar dataKey="avg" fill="#8b5cf6" name="Latest Avg Fare" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
      <div className="bg-white rounded-xl border p-6 shadow-sm">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Key Insights</h2>
        <div className="space-y-3">
          <div className="flex items-start gap-3">
            <span className="w-2 h-2 bg-airintel-500 rounded-full mt-2" />
            <p className="text-sm text-gray-600"><strong>Last-minute bookings (T+1)</strong> cost approximately 51% more than bookings made 45+ days in advance.</p>
          </div>
          <div className="flex items-start gap-3">
            <span className="w-2 h-2 bg-green-500 rounded-full mt-2" />
            <p className="text-sm text-gray-600"><strong>Optimal booking window</strong> appears to be 15-30 days before travel for the best price-to-flexibility ratio.</p>
          </div>
        </div>
      </div>
    </div>
  );
}
