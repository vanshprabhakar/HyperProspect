import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';
import ProspectSearch from './pages/ProspectSearch';
import ProspectProfile from './pages/ProspectProfile';
import Alerts from './pages/Alerts';
import ClientIntelligence from './pages/ClientIntelligence';
import ClientIntelligenceCompliance from './pages/ClientIntelligenceCompliance';
import CompanyAnalysis from './pages/CompanyAnalysis';

function App() {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/search" element={<ProspectSearch />} />
          <Route path="/prospect/:id" element={<ProspectProfile />} />
          <Route path="/alerts" element={<Alerts />} />
          <Route path="/analyze" element={<CompanyAnalysis />} />
          <Route path="/client-intelligence" element={<ClientIntelligenceCompliance />} />
          <Route path="/client-intelligence/health" element={<ClientIntelligence />} />
          <Route path="/saved" element={<Navigate to="/search" replace />} />
          <Route path="/settings" element={<Navigate to="/" replace />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </Layout>
    </Router>
  );
}

export default App;
