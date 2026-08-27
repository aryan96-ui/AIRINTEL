import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Shield } from "lucide-react";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const navigate = useNavigate();

  const handleLogin = (e: React.FormEvent) => {
    e.preventDefault();
    navigate("/dashboard");
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-airintel-900 to-airintel-700 flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl shadow-xl p-8 w-full max-w-md">
        <div className="text-center mb-8">
          <div className="w-16 h-16 bg-airintel-100 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <Shield className="w-8 h-8 text-airintel-600" />
          </div>
          <h1 className="text-2xl font-bold text-gray-900">AIRINTEL</h1>
          <p className="text-sm text-gray-500 mt-1">Airfare Intelligence Platform</p>
        </div>
        <form onSubmit={handleLogin} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Email</label>
            <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} placeholder="admin@airintel.in"
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-airintel-500 focus:border-airintel-500 text-sm" />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Password</label>
            <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="••••••••"
              className="w-full px-4 py-2.5 border border-gray-300 rounded-lg focus:ring-2 focus:ring-airintel-500 focus:border-airintel-500 text-sm" />
          </div>
          <button type="submit" className="w-full bg-airintel-600 text-white py-2.5 rounded-lg font-medium hover:bg-airintel-700 transition-colors">Sign In</button>
        </form>
        <div className="mt-6 p-3 bg-yellow-50 border border-yellow-200 rounded-lg">
          <p className="text-xs text-yellow-800 text-center"><strong>MVP Demo:</strong> Click Sign In to access the dashboard. Real auth uses Supabase.</p>
        </div>
        <p className="text-center text-xs text-gray-400 mt-4">SIH26056 • Ministry of Statistics &amp; Programme Implementation</p>
      </div>
    </div>
  );
}
