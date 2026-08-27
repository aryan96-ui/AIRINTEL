import { useEffect, useState } from "react";
import { Plane } from "lucide-react";
import { fetchAirlines } from "../services/api";
import type { Airline } from "../types/api";

const SAMPLE_AIRLINES: Airline[] = [
  { id: "1", name: "IndiGo", code: "6E", share: "6E" },
  { id: "2", name: "SpiceJet", code: "SG", share: "SG" },
  { id: "3", name: "Air India", code: "AI", share: "AI" },
  { id: "4", name: "Go First", code: "G8", share: "G8" },
  { id: "5", name: "AirAsia India", code: "IX", share: "IX" },
  { id: "6", name: "Vistara", code: "UK", share: "UK" },
  { id: "7", name: "Akasa Air", code: "QP", share: "QP" },
];

export default function Airlines() {
  const [airlines, setAirlines] = useState<Airline[]>(SAMPLE_AIRLINES);
  useEffect(() => { fetchAirlines().then(setAirlines).catch(console.error); }, []);

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Airlines</h1>
        <p className="text-sm text-gray-500 mt-1">{airlines.length} airlines tracked in the dataset</p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {airlines.map((airline) => (
          <div key={airline.id} className="bg-white rounded-xl border border-gray-200 p-6 shadow-sm hover:shadow-md transition-shadow">
            <div className="flex items-center gap-4">
              <div className="w-12 h-12 bg-airintel-50 rounded-lg flex items-center justify-center">
                <Plane className="w-6 h-6 text-airintel-600" />
              </div>
              <div>
                <h3 className="font-semibold text-gray-900">{airline.name}</h3>
                <p className="text-sm text-gray-500">Code: {airline.code}</p>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
