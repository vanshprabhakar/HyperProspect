import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import SectionCard from '../components/SectionCard';
import SignalCard from '../components/SignalCard';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';
import { TrendingUp, Users, Target, DollarSign } from 'lucide-react';

const Dashboard = () => {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [stats, setStats] = useState(null);
  const [recentSignals, setRecentSignals] = useState([]);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 1000));

      setStats({
        totalProspects: 1247,
        activeSignals: 38,
        hotLeads: 12,
        engagement: 68,
      });

      setRecentSignals([
        {
          id: 1,
          company: 'Acme Financial',
          industry: 'Financial Services',
          type: 'funding',
          priority: 'High',
          title: 'Raised $50M Series B',
          description: 'Led by Sequoia Capital with participation from existing investors. This indicates strong growth momentum and budget availability.',
          timestamp: '2 hours ago',
        },
        {
          id: 2,
          company: 'TechCore Systems',
          industry: 'Technology',
          type: 'hiring',
          priority: 'High',
          title: 'Posted 15 AI/ML job openings',
          description: 'Significant expansion of engineering team with focus on machine learning infrastructure.',
          timestamp: '4 hours ago',
        },
        {
          id: 3,
          company: 'DataFlow Inc',
          industry: 'Data Analytics',
          type: 'news',
          priority: 'Medium',
          title: 'Announced new product launch',
          description: 'Launching enterprise analytics platform next quarter, targeting Fortune 500 companies.',
          timestamp: '6 hours ago',
        },
      ]);

      setLoading(false);
    } catch (err) {
      setError('Failed to load dashboard data. Please try again.');
      setLoading(false);
    }
  };

  if (loading) {
    return <LoadingSpinner fullScreen />;
  }

  return (
    <div>
      <Header
        title="Dashboard"
        subtitle="Overview of your sales intelligence insights"
      />

      {error && (
        <ErrorMessage message={error} onDismiss={() => setError(null)} />
      )}

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div className="card p-6">
          <div className="flex items-center justify-between mb-2">
            <span className="text-gray-600 text-sm font-medium">Total Prospects</span>
            <Users className="text-primary-600" size={20} />
          </div>
          <p className="text-3xl font-bold text-gray-900">{stats?.totalProspects.toLocaleString()}</p>
          <p className="text-sm text-green-600 mt-1">↑ 12% from last month</p>
        </div>

        <div className="card p-6">
          <div className="flex items-center justify-between mb-2">
            <span className="text-gray-600 text-sm font-medium">Active Signals</span>
            <TrendingUp className="text-blue-600" size={20} />
          </div>
          <p className="text-3xl font-bold text-gray-900">{stats?.activeSignals}</p>
          <p className="text-sm text-green-600 mt-1">↑ 8% from last week</p>
        </div>

        <div className="card p-6">
          <div className="flex items-center justify-between mb-2">
            <span className="text-gray-600 text-sm font-medium">Hot Leads</span>
            <Target className="text-red-600" size={20} />
          </div>
          <p className="text-3xl font-bold text-gray-900">{stats?.hotLeads}</p>
          <p className="text-sm text-green-600 mt-1">↑ 3 new today</p>
        </div>

        <div className="card p-6">
          <div className="flex items-center justify-between mb-2">
            <span className="text-gray-600 text-sm font-medium">Engagement Rate</span>
            <DollarSign className="text-green-600" size={20} />
          </div>
          <p className="text-3xl font-bold text-gray-900">{stats?.engagement}%</p>
          <p className="text-sm text-green-600 mt-1">↑ 5% from last month</p>
        </div>
      </div>

      {/* Recent Signals */}
      <SectionCard title="Recent Signals" action="View All">
        <div className="space-y-4">
          {recentSignals.map((signal) => (
            <SignalCard key={signal.id} signal={signal} />
          ))}
        </div>
      </SectionCard>

      {/* Quick Actions */}
      <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-6">
        <SectionCard title="Top Prospects">
          <div className="space-y-3">
            {['Acme Financial', 'TechCore Systems', 'DataFlow Inc'].map((company, idx) => (
              <div key={idx} className="flex items-center justify-between py-2">
                <div>
                  <p className="font-medium text-gray-900">{company}</p>
                  <p className="text-sm text-gray-600">Score: {95 - idx * 5}</p>
                </div>
                <button className="text-primary-600 hover:text-primary-700 text-sm font-medium">
                  View
                </button>
              </div>
            ))}
          </div>
        </SectionCard>

        <SectionCard title="Upcoming Tasks">
          <div className="space-y-3">
            <div className="flex items-start space-x-3 py-2">
              <input type="checkbox" className="mt-1" />
              <div>
                <p className="font-medium text-gray-900">Follow up with Acme Financial</p>
                <p className="text-sm text-gray-600">Due today</p>
              </div>
            </div>
            <div className="flex items-start space-x-3 py-2">
              <input type="checkbox" className="mt-1" />
              <div>
                <p className="font-medium text-gray-900">Review new funding signals</p>
                <p className="text-sm text-gray-600">Due tomorrow</p>
              </div>
            </div>
            <div className="flex items-start space-x-3 py-2">
              <input type="checkbox" className="mt-1" />
              <div>
                <p className="font-medium text-gray-900">Prepare pitch for TechCore</p>
                <p className="text-sm text-gray-600">Due in 2 days</p>
              </div>
            </div>
          </div>
        </SectionCard>

        <SectionCard title="Pipeline Summary">
          <div className="space-y-4">
            <div>
              <div className="flex items-center justify-between mb-1">
                <span className="text-sm text-gray-600">Qualified Leads</span>
                <span className="text-sm font-medium text-gray-900">24</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div className="bg-blue-600 h-2 rounded-full" style={{ width: '60%' }} />
              </div>
            </div>
            <div>
              <div className="flex items-center justify-between mb-1">
                <span className="text-sm text-gray-600">In Negotiation</span>
                <span className="text-sm font-medium text-gray-900">8</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div className="bg-yellow-600 h-2 rounded-full" style={{ width: '40%' }} />
              </div>
            </div>
            <div>
              <div className="flex items-center justify-between mb-1">
                <span className="text-sm text-gray-600">Closed Won</span>
                <span className="text-sm font-medium text-gray-900">12</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div className="bg-green-600 h-2 rounded-full" style={{ width: '80%' }} />
              </div>
            </div>
          </div>
        </SectionCard>
      </div>
    </div>
  );
};

export default Dashboard;
