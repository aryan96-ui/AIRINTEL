import { useEffect, useState } from "react";
import { Database, CheckCircle, Clock, AlertTriangle } from "lucide-react";
import { fetchDataSources } from "../services/api";
import type { DataSource } from "../types/api";

const SAMPLE_SOURCES: DataSource[] = [
  { source_name: "Sample Data Generator", type: "internal", status: "completed", last_run: "2025-04-15T10:30:00Z", records_collected: 4500, error_message: null, description: "Generated sample data for MVP demonstration", is_live: false },
  { source_name: "IndiGo Fares (Permitted)", type: "web", status: "pending", last_run: null, records_collected: 0, error_message: null, description: "Permitted fare data from IndiGo (when API available)", is_live: false },
];

const statusConfig: Record<string, { icon: typeof CheckCircle; color: string; bg: string }> = {
  completed: { icon: CheckCircle, color: "text-green-600", bg: "bg-green-50" },
  running: { icon: Clock, color: "text-blue-600", bg: "bg-blue-50" },
  failed: { icon: AlertTriangle, color: "text-red-600", bg: "bg-red-50" },
  pending: { icon: Clock, color: "text-gray-500", bg: "bg-gray-50" },
};

export default function DataSources() {
  const [sources, setSources] = useState<DataSource[]>(SAMPLE_SOURCES);
  useEffect(() => { fetchDataSources().then(setSources).catch(console.error); }, []);

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Data Sources</h1>
        <p className="text-sm text-gray-500 mt-1">Status of data collection sources and pipelines</p>
      </div>
      <div className="space-y-4">
        {sources.map((source) => {
          const config = statusConfig[source.status] || statusConfig.pending;
          const Icon = config.icon;
          return (
            <div key={source.source_name} className="bg-white rounded-xl border border-gray-200 p-6 shadow-sm">
              <div className="flex items-start gap-4">
                <div className={`w-10 h-10 rounded-lg flex items-center justify-center ${config.bg}`}>
                  <Database className={`w-5 h-5 ${config.color}`} />
                </div>
                <div>
                  <div className="flex items-center gap-2">
                    <h3 className="font-semibold text-gray-900">{source.source_name}</h3>
                    {!source.is_live && <span className="px-2 py-0.5 bg-yellow-100 text-yellow-800 text-xs rounded-full">Sample / Demo</span>}
                  </div>
                  <p className="text-sm text-gray-500 mt-1">{source.description}</p>
                  <div className="flex items-center gap-4 mt-3 text-sm">
                    <div className="flex items-center gap-1"><Icon className={`w-4 h-4 ${config.color}`} /><span className="capitalize">{source.status}</span></div>
                    <span className="text-gray-400">•</span>
                    <span>{source.records_collected.toLocaleString()} records</span>
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>
      <div className="bg-amber-50 border border-amber-200 rounded-xl p-6">
        <h3 className="font-semibold text-amber-900 mb-2">Data Transparency</h3>
        <p className="text-sm text-amber-800">Currently, AIRINTEL uses <strong>sample/synthetic data</strong> for demonstration purposes. Live data collection from airline portals requires formal data agreements.</p>
      </div>
    </div>
  );
}
