import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import SearchBar from '../components/SearchBar';
import SignalCard from '../components/SignalCard';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';

const Alerts = () => {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState('all');
  const [signals, setSignals] = useState([]);

  const tabs = [
    { id: 'all', label: 'All Alerts', count: 7 },
    { id: 'new', label: 'New', count: 3, badge: true },
    { id: 'funding', label: 'Funding', count: 0 },
    { id: 'hiring', label: 'Hiring', count: 0 },
    { id: 'news', label: 'News', count: 0 },
  ];

  useEffect(() => {
    fetchSignals();
  }, [activeTab]);

  const fetchSignals = async () => {
    try {
      setLoading(true);
      // Simulate API call
      await new Promise(resolve => setTimeout(resolve, 800));

      const mockSignals = [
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
        {
          id: 4,
          company: 'CloudScale Technologies',
          industry: 'Cloud Computing',
          type: 'funding',
          priority: 'High',
          title: 'Secured $30M in Series A funding',
          description: 'Investment led by Andreessen Horowitz to expand cloud infrastructure platform.',
          timestamp: '8 hours ago',
        },
        {
          id: 5,
          company: 'HealthTech Innovations',
          industry: 'Healthcare',
          type: 'hiring',
          priority: 'Medium',
          title: 'Hiring Head of Sales',
          description: 'Looking for experienced sales leader to build out enterprise sales team.',
          timestamp: '1 day ago',
        },
        {
          id: 6,
          company: 'RetailOS',
          industry: 'Retail Technology',
          type: 'news',
          priority: 'Medium',
          title: 'Partnership with major retailer announced',
          description: 'Signed multi-year agreement with national retail chain for POS systems.',
          timestamp: '1 day ago',
        },
        {
          id: 7,
          company: 'FinanceAI',
          industry: 'Financial Technology',
          type: 'funding',
          priority: 'High',
          title: 'Raised $100M Series C',
          description: 'Major funding round to accelerate AI-powered financial advisory platform.',
          timestamp: '2 days ago',
        },
      ];

      // Filter based on active tab
      let filtered = mockSignals;
      if (activeTab !== 'all') {
        if (activeTab === 'new') {
          filtered = mockSignals.slice(0, 3); // First 3 are "new"
        } else {
          filtered = mockSignals.filter(s => s.type === activeTab);
        }
      }

      setSignals(filtered);
      setLoading(false);
    } catch (err) {
      setError('Failed to load alerts. Please try again.');
      setLoading(false);
    }
  };

  return (
    <div>
      <Header
        title="Alerts & Signals"
        subtitle="Stay updated on buying signals from your target prospects."
        action={
          <button className="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded-lg font-medium transition-colors flex items-center space-x-2">
            <span className="w-2 h-2 bg-white rounded-full animate-pulse"></span>
            <span>3 New</span>
          </button>
        }
      />

      {/* Search Bar */}
      <div className="mb-6">
        <SearchBar placeholder="Search companies, prospects, or signals..." />
      </div>

      {error && (
        <div className="mb-6">
          <ErrorMessage message={error} onDismiss={() => setError(null)} />
        </div>
      )}

      {/* Tabs */}
      <div className="flex items-center space-x-1 border-b border-gray-200 mb-6">
        {tabs.map((tab) => (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`px-4 py-3 font-medium text-sm transition-colors relative ${
              activeTab === tab.id
                ? 'text-primary-600 border-b-2 border-primary-600'
                : 'text-gray-600 hover:text-gray-900'
            }`}
          >
            <span className="flex items-center space-x-2">
              <span>{tab.label}</span>
              <span className={`text-xs ${activeTab === tab.id ? 'text-primary-600' : 'text-gray-500'}`}>
                ({tab.count})
              </span>
            </span>
          </button>
        ))}
      </div>

      {/* Signals List */}
      {loading ? (
        <div className="flex justify-center py-12">
          <LoadingSpinner size="lg" />
        </div>
      ) : signals.length === 0 ? (
        <div className="text-center py-12">
          <p className="text-gray-600">No signals found for this filter.</p>
        </div>
      ) : (
        <div className="space-y-4">
          {signals.map((signal) => (
            <SignalCard key={signal.id} signal={signal} />
          ))}
        </div>
      )}

      {/* Load More */}
      {!loading && signals.length > 0 && (
        <div className="mt-8 text-center">
          <button className="btn-secondary">
            Load More Signals
          </button>
        </div>
      )}
    </div>
  );
};

export default Alerts;
