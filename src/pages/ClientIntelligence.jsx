import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import SectionCard from '../components/SectionCard';
import ClientImpactCard from '../components/ClientImpactCard';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';
import { TrendingUp, AlertTriangle, DollarSign, Users } from 'lucide-react';

const ClientIntelligence = () => {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [stats, setStats] = useState(null);
  const [clients, setClients] = useState([]);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchClientData();
  }, [filter]);

  const fetchClientData = async () => {
    try {
      setLoading(true);
      await new Promise(resolve => setTimeout(resolve, 1000));

      setStats({
        totalClients: 47,
        atRisk: 5,
        totalARR: '$2.4M',
        avgHealthScore: 78,
      });

      const mockClients = [
        {
          id: 1,
          name: 'Enterprise Corp',
          industry: 'Technology',
          arr: '$250K',
          healthScore: 92,
          engagement: 85,
          trend: 'up',
          change: '+12%',
          alerts: ['Increased usage by 25%', 'Renewed contract early'],
        },
        {
          id: 2,
          name: 'Global Finance Inc',
          industry: 'Financial Services',
          arr: '$180K',
          healthScore: 45,
          engagement: 35,
          trend: 'down',
          change: '-18%',
          alerts: ['Usage dropped 30%', 'No login in 2 weeks', 'Support tickets increased'],
        },
        {
          id: 3,
          name: 'HealthTech Solutions',
          industry: 'Healthcare',
          arr: '$320K',
          healthScore: 88,
          engagement: 90,
          trend: 'up',
          change: '+8%',
          alerts: ['Added 5 new users', 'Exploring enterprise plan'],
        },
        {
          id: 4,
          name: 'RetailPro Systems',
          industry: 'Retail',
          arr: '$150K',
          healthScore: 65,
          engagement: 60,
          trend: 'stable',
          change: '+2%',
          alerts: ['Consistent usage', 'Contract renewal in 60 days'],
        },
        {
          id: 5,
          name: 'Manufacturing Hub',
          industry: 'Manufacturing',
          arr: '$95K',
          healthScore: 38,
          engagement: 28,
          trend: 'down',
          change: '-25%',
          alerts: ['Champion left company', 'Support satisfaction declining'],
        },
        {
          id: 6,
          name: 'EduTech Academy',
          industry: 'Education',
          arr: '$210K',
          healthScore: 82,
          engagement: 78,
          trend: 'up',
          change: '+15%',
          alerts: ['Expanding to 3 new departments', 'Positive feedback from users'],
        },
      ];

      // Filter clients based on selection
      let filtered = mockClients;
      if (filter === 'at-risk') {
        filtered = mockClients.filter(c => c.healthScore < 60);
      } else if (filter === 'healthy') {
        filtered = mockClients.filter(c => c.healthScore >= 80);
      } else if (filter === 'growth') {
        filtered = mockClients.filter(c => c.trend === 'up');
      }

      setClients(filtered);
      setLoading(false);
    } catch (err) {
      setError('Failed to load client intelligence data. Please try again.');
      setLoading(false);
    }
  };

  if (loading) {
    return <LoadingSpinner fullScreen />;
  }

  return (
    <div>
      <Header
        title="Client Intelligence"
        subtitle="Monitor and analyze your existing client relationships"
        action={
          <button className="btn-primary">
            Export Report
          </button>
        }
      />

      {error && (
        <div className="mb-6">
          <ErrorMessage message={error} onDismiss={() => setError(null)} />
        </div>
      )}

      {/* Stats Overview */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div className="card p-6">
          <div className="flex items-center justify-between mb-2">
            <span className="text-gray-600 text-sm font-medium">Total Clients</span>
            <Users className="text-primary-600" size={20} />
          </div>
          <p className="text-3xl font-bold text-gray-900">{stats?.totalClients}</p>
          <p className="text-sm text-green-600 mt-1">↑ 3 new this month</p>
        </div>

        <div className="card p-6">
          <div className="flex items-center justify-between mb-2">
            <span className="text-gray-600 text-sm font-medium">At Risk</span>
            <AlertTriangle className="text-red-600" size={20} />
          </div>
          <p className="text-3xl font-bold text-gray-900">{stats?.atRisk}</p>
          <p className="text-sm text-red-600 mt-1">Requires immediate attention</p>
        </div>

        <div className="card p-6">
          <div className="flex items-center justify-between mb-2">
            <span className="text-gray-600 text-sm font-medium">Total ARR</span>
            <DollarSign className="text-green-600" size={20} />
          </div>
          <p className="text-3xl font-bold text-gray-900">{stats?.totalARR}</p>
          <p className="text-sm text-green-600 mt-1">↑ 15% from last quarter</p>
        </div>

        <div className="card p-6">
          <div className="flex items-center justify-between mb-2">
            <span className="text-gray-600 text-sm font-medium">Avg Health Score</span>
            <TrendingUp className="text-blue-600" size={20} />
          </div>
          <p className="text-3xl font-bold text-gray-900">{stats?.avgHealthScore}</p>
          <p className="text-sm text-green-600 mt-1">↑ 5 points this month</p>
        </div>
      </div>

      {/* Filters */}
      <div className="flex items-center space-x-3 mb-6">
        <span className="text-sm font-medium text-gray-700">Filter by:</span>
        <div className="flex space-x-2">
          {[
            { value: 'all', label: 'All Clients' },
            { value: 'at-risk', label: 'At Risk' },
            { value: 'healthy', label: 'Healthy' },
            { value: 'growth', label: 'Growth' },
          ].map((f) => (
            <button
              key={f.value}
              onClick={() => setFilter(f.value)}
              className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
                filter === f.value
                  ? 'bg-primary-600 text-white'
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
            >
              {f.label}
            </button>
          ))}
        </div>
      </div>

      {/* Clients Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        {clients.map((client) => (
          <ClientImpactCard key={client.id} client={client} />
        ))}
      </div>

      {/* Insights Section */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <SectionCard title="Key Insights">
          <div className="space-y-4">
            <div className="p-4 bg-red-50 border border-red-200 rounded-lg">
              <div className="flex items-start space-x-3">
                <AlertTriangle className="text-red-600 flex-shrink-0 mt-0.5" size={20} />
                <div>
                  <h4 className="font-medium text-red-900 mb-1">5 Clients at Risk</h4>
                  <p className="text-sm text-red-800">
                    Health scores below 60. Immediate action recommended to prevent churn.
                  </p>
                </div>
              </div>
            </div>

            <div className="p-4 bg-green-50 border border-green-200 rounded-lg">
              <div className="flex items-start space-x-3">
                <TrendingUp className="text-green-600 flex-shrink-0 mt-0.5" size={20} />
                <div>
                  <h4 className="font-medium text-green-900 mb-1">Strong Growth Trend</h4>
                  <p className="text-sm text-green-800">
                    6 clients showing increased engagement. Consider upsell opportunities.
                  </p>
                </div>
              </div>
            </div>

            <div className="p-4 bg-blue-50 border border-blue-200 rounded-lg">
              <div className="flex items-start space-x-3">
                <DollarSign className="text-blue-600 flex-shrink-0 mt-0.5" size={20} />
                <div>
                  <h4 className="font-medium text-blue-900 mb-1">Renewal Season</h4>
                  <p className="text-sm text-blue-800">
                    12 contracts up for renewal in next 90 days. Start outreach now.
                  </p>
                </div>
              </div>
            </div>
          </div>
        </SectionCard>

        <SectionCard title="Recommended Actions">
          <div className="space-y-3">
            <div className="p-4 border border-gray-200 rounded-lg hover:shadow-md transition-shadow cursor-pointer">
              <div className="flex items-center justify-between mb-2">
                <h4 className="font-medium text-gray-900">Schedule QBR with Global Finance Inc</h4>
                <span className="text-xs text-red-600 font-medium">Urgent</span>
              </div>
              <p className="text-sm text-gray-600">Usage down 30%, health score: 45</p>
            </div>

            <div className="p-4 border border-gray-200 rounded-lg hover:shadow-md transition-shadow cursor-pointer">
              <div className="flex items-center justify-between mb-2">
                <h4 className="font-medium text-gray-900">Upsell opportunity at HealthTech Solutions</h4>
                <span className="text-xs text-green-600 font-medium">High Priority</span>
              </div>
              <p className="text-sm text-gray-600">Exploring enterprise plan, 90% engagement</p>
            </div>

            <div className="p-4 border border-gray-200 rounded-lg hover:shadow-md transition-shadow cursor-pointer">
              <div className="flex items-center justify-between mb-2">
                <h4 className="font-medium text-gray-900">Address Manufacturing Hub concerns</h4>
                <span className="text-xs text-red-600 font-medium">Urgent</span>
              </div>
              <p className="text-sm text-gray-600">Champion left, support satisfaction declining</p>
            </div>

            <div className="p-4 border border-gray-200 rounded-lg hover:shadow-md transition-shadow cursor-pointer">
              <div className="flex items-center justify-between mb-2">
                <h4 className="font-medium text-gray-900">Prepare renewal for RetailPro Systems</h4>
                <span className="text-xs text-yellow-600 font-medium">Medium</span>
              </div>
              <p className="text-sm text-gray-600">Contract renewal in 60 days</p>
            </div>
          </div>
        </SectionCard>
      </div>
    </div>
  );
};

export default ClientIntelligence;
