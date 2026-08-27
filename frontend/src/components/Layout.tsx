import { Outlet, NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  TrendingUp,
  Map,
  Plane,
  BarChart3,
  AlertTriangle,
  Database,
  Shield,
} from "lucide-react";

const navItems = [
  { to: "/dashboard", icon: LayoutDashboard, label: "Dashboard" },
  { to: "/index", icon: TrendingUp, label: "Price Index" },
  { to: "/routes", icon: Map, label: "Routes" },
  { to: "/airlines", icon: Plane, label: "Airlines" },
  { to: "/analytics", icon: BarChart3, label: "Analytics" },
  { to: "/anomalies", icon: AlertTriangle, label: "Anomalies" },
  { to: "/data-sources", icon: Database, label: "Data Sources" },
];

export default function Layout() {
  return (
    <div className="flex h-screen bg-gray-50">
      {/* Sidebar */}
      <aside className="w-64 bg-airintel-900 text-white flex flex-col">
        {/* Logo */}
        <div className="p-6 border-b border-airintel-700">
          <h1 className="text-xl font-bold tracking-tight">AIRINTEL</h1>
          <p className="text-xs text-airintel-300 mt-1">
            Airfare Intelligence
          </p>
        </div>

        {/* Navigation */}
        <nav className="flex-1 p-4 space-y-1">
          {navItems.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              className={({ isActive }) =>
                `flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-colors ${
                  isActive
                    ? "bg-airintel-700 text-white"
                    : "text-airintel-200 hover:bg-airintel-800 hover:text-white"
                }`
              }
            >
              <item.icon className="w-5 h-5" />
              {item.label}
            </NavLink>
          ))}
        </nav>

        {/* Footer */}
        <div className="p-4 border-t border-airintel-700">
          <div className="flex items-center gap-2 text-xs text-airintel-300">
            <Shield className="w-4 h-4" />
            <span>SIH26056 • MoSPI</span>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-auto">
        <div className="p-8">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
