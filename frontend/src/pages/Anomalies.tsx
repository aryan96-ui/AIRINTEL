import { useEffect, useState } from "react";
import { AlertTriangle, AlertCircle, Info } from "lucide-react";
import { fetchAnomalies } from "../services/api";
import type { Anomaly } from "../types/api";

const SAMPLE_ANOMALIES: Anomaly[] = [
  { id: "1", route_code: "DEL-BOM", airline_code: "SG", travel_date: "2025-04-10", total_fare: 12500, expected_range: { min: 3800, max: 7200 }, anomaly_score: -0.35, severity: "critical", description: "Fare of Rs.12,500 on DEL-BOM is significantly higher than expected", detected_at: "2025-04-10T12:00:00Z" },
  { id: "2", route_code: "BOM-BLR", airline_code: "6E", travel_date: "2025-04-12", total_fare: 1800, expected_range: { min: 3200, max: 5500 }, anomaly_score: -0.22, severity: "high", description: "Fare of Rs.1,800 on BOM-BLR is unusually low", detected_at: "2025-04-12T12:00:00Z" },
];

const severityConfig: Record<string, { color: string; icon: typeof AlertTriangle }> = {
  critical: { color: "bg-red-100 text-red-800 border-red-200", icon: AlertTriangle },
  high: { color: "bg-orange-100 text-orange-800 border-orange-200", icon: AlertCircle },
  medium: { color: "bg-yellow-100 text-yellow-800 border-yellow-200", icon: AlertCircle },
  low: { color: "bg-blue-100 text-blue-800 border-blue-200", icon: Info },
};

export default function Anomalies() {
  const [anomalies, setAnomalies] = useState<Anomaly[]>(SAMPLE_ANOMALIES);
  const [filter, setFilter] = useState<string | null>(null);

  useEffect(() => { fetchAnomalies(filter || undefined).then(setAnomalies).catch(console.error); }, [filter]);

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Anomalies</h1>
        <p className="text-sm text-gray-500 mt-1">Detected fare anomalies using Isolation Forest algorithm</p>
      </div>
      <div className="flex gap-2">
        {["all", "critical", "high", "medium", "low"].map((s) => (
          <button key={s} onClick={() => setFilter(s === "all" ? null : s)}
            className={`px-4 py-2 rounded-lg text-sm font-medium ${(s === "all" && !filter) || filter === s ? "bg-airintel-600 text-white" : "bg-white border text-gray-600 hover:bg-gray-50"}`}>
            {s.charAt(0).toUpperCase() + s.slice(1)}
          </button>
        ))}
      </div>
      <div className="space-y-4">
        {anomalies.map((anomaly) => {
          const config = severityConfig[anomaly.severity] || severityConfig.low;
          const Icon = config.icon;
          const borderColor = anomaly.severity === "critical" ? "border-l-red-500" : anomaly.severity === "high" ? "border-l-orange-500" : "border-l-yellow-500";
          return (
            <div key={anomaly.id} className={`bg-white rounded-xl border p-6 shadow-sm border-l-4 ${borderColor}`}>
              <div className="flex items-start gap-3">
                <Icon className="w-5 h-5 mt-0.5 text-gray-500" />
                <div>
                  <div className="flex items-center gap-2 mb-1">
                    <span className={`px-2 py-0.5 rounded-full text-xs font-medium border ${config.color}`}>{anomaly.severity.toUpperCase()}</span>
                    <span className="text-sm text-gray-500">{anomaly.route_code} - {anomaly.airline_code}</span>
                  </div>
                  <p className="text-sm text-gray-700">{anomaly.description}</p>
                  <div className="flex items-center gap-4 mt-2 text-xs text-gray-500">
                    <span>Fare: Rs.{anomaly.total_fare.toLocaleString()}</span>
                    <span>Expected: Rs.{anomaly.expected_range.min.toLocaleString()} - Rs.{anomaly.expected_range.max.toLocaleString()}</span>
                    <span>Score: {anomaly.anomaly_score.toFixed(3)}</span>
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>
      <div className="bg-gray-50 rounded-xl border p-6">
        <h3 className="font-semibold text-gray-900 mb-2">Detection Method</h3>
        <p className="text-sm text-gray-600">Anomalies are detected using Isolation Forest (unsupervised ML). Features: total_fare, advance_days, day_of_week. Contamination: 5%.</p>
      </div>
    </div>
  );
}
