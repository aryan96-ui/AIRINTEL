import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import Layout from "./components/Layout";
import Dashboard from "./pages/Dashboard";
import IndexPage from "./pages/IndexPage";
import RoutesPage from "./pages/RoutesPage";
import Airlines from "./pages/Airlines";
import Analytics from "./pages/Analytics";
import Anomalies from "./pages/Anomalies";
import DataSources from "./pages/DataSources";
import Login from "./pages/Login";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/" element={<Layout />}>
          <Route index element={<Navigate to="/dashboard" replace />} />
          <Route path="dashboard" element={<Dashboard />} />
          <Route path="index" element={<IndexPage />} />
          <Route path="routes" element={<RoutesPage />} />
          <Route path="airlines" element={<Airlines />} />
          <Route path="analytics" element={<Analytics />} />
          <Route path="anomalies" element={<Anomalies />} />
          <Route path="data-sources" element={<DataSources />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
