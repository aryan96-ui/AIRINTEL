import { useEffect, useState } from "react";
import { MapContainer, TileLayer, Marker, Popup } from "react-leaflet";
import L from "leaflet";
import { fetchRoutes } from "../services/api";
import type { Route } from "../types/api";

delete (L.Icon.Default.prototype as unknown as Record<string, unknown>)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon-2x.png",
  iconUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png",
  shadowUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png",
});

const SAMPLE_ROUTES: Route[] = [
  { id: "1", route_code: "DEL-BOM", origin: { iata_code: "DEL", city: "Delhi", name: "IGI Airport" }, destination: { iata_code: "BOM", city: "Mumbai", name: "CSM Airport" }, distance_km: 1190 },
  { id: "2", route_code: "DEL-MAA", origin: { iata_code: "DEL", city: "Delhi", name: "IGI Airport" }, destination: { iata_code: "MAA", city: "Chennai", name: "Chennai Airport" }, distance_km: 1760 },
  { id: "3", route_code: "BOM-BLR", origin: { iata_code: "BOM", city: "Mumbai", name: "CSM Airport" }, destination: { iata_code: "BLR", city: "Bangalore", name: "KIA Airport" }, distance_km: 840 },
  { id: "4", route_code: "DEL-BLR", origin: { iata_code: "DEL", city: "Delhi", name: "IGI Airport" }, destination: { iata_code: "BLR", city: "Bangalore", name: "KIA Airport" }, distance_km: 1740 },
  { id: "5", route_code: "DEL-CCU", origin: { iata_code: "DEL", city: "Delhi", name: "IGI Airport" }, destination: { iata_code: "CCU", city: "Kolkata", name: "NSCBI Airport" }, distance_km: 1300 },
];

const AIRPORT_POSITIONS: Record<string, [number, number]> = {
  DEL: [28.5562, 77.1], BOM: [19.0896, 72.8656], BLR: [13.1986, 77.7066],
  MAA: [12.9941, 80.1709], CCU: [22.652, 88.4463], HYD: [17.2403, 78.4294],
};

export default function RoutesPage() {
  const [routes, setRoutes] = useState<Route[]>(SAMPLE_ROUTES);
  useEffect(() => { fetchRoutes().then(setRoutes).catch(console.error); }, []);

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Routes</h1>
        <p className="text-sm text-gray-500 mt-1">{routes.length} monitored routes across India</p>
      </div>
      <div className="bg-white rounded-xl border p-4 shadow-sm">
        <MapContainer center={[22.5, 80]} zoom={5} style={{ height: "400px", width: "100%" }}>
          <TileLayer attribution='&copy; <a href="https://osm.org">OpenStreetMap</a>' url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
          {Object.entries(AIRPORT_POSITIONS).map(([code, pos]) => (
            <Marker key={code} position={pos}><Popup>{code}</Popup></Marker>
          ))}
        </MapContainer>
      </div>
      <div className="bg-white rounded-xl border shadow-sm overflow-hidden">
        <table className="w-full">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Route</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Origin</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Destination</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Distance</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-200">
            {routes.map((route) => (
              <tr key={route.id} className="hover:bg-gray-50">
                <td className="px-6 py-4 font-medium text-gray-900">{route.route_code}</td>
                <td className="px-6 py-4 text-gray-600">{route.origin.city} ({route.origin.iata_code})</td>
                <td className="px-6 py-4 text-gray-600">{route.destination.city} ({route.destination.iata_code})</td>
                <td className="px-6 py-4 text-gray-600">{route.distance_km.toLocaleString()} km</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
