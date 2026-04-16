import React, { useState, useEffect } from 'react';
import Header from '../components/Header';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';
import {
  AlertTriangle,
  TrendingUp,
  DollarSign,
  Shield,
  ArrowUpRight,
  Clock,
  CheckCircle2,
  XCircle
} from 'lucide-react';

const ClientIntelligenceCompliance = () => {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [data, setData] = useState(null);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchComplianceImpact();
  }, []);

  const fetchComplianceImpact = async () => {
    try {
      setLoading(true);
      // Simulate API call - in production, use: axios.get('/api/client-impact')
      await new Promise(resolve => setTimeout(resolve, 1000));

      // Mock data based on integrated_system.py output
      setData({
        overview: {
          totalClients: 7,
          impactedClients: 6,
          complianceChanges: 4,
          totalRecommendations: 11,
          potentialMrrIncrease: '$61,500'
        },
        complianceUpdates: [
          {
            change: 'New RBI Enhanced KYC Guidelines 2024',
            industry: 'fintech',
            impact: 'Enhanced KYC rules requiring stronger verification including liveness detection',
            severity: 'critical',
            effectiveDate: '2024-06-01'
          },
          {
            change: 'IRDAI Customer Verification Update',
            industry: 'insurance',
            impact: 'Insurance companies must implement face matching for policy issuance',
            severity: 'high',
            effectiveDate: '2024-05-15'
          },
          {
            change: 'SEBI Demat Account Opening Rules',
            industry: 'investment',
            impact: 'Enhanced verification for demat account opening',
            severity: 'high',
            effectiveDate: '2024-07-01'
          }
        ],
        clientImpact: [
          {
            client: 'Razorpay',
            complianceIssues: 2,
            missingServices: ['Liveness'],
            currentMrr: 15000,
            recommendations: [
              {
                recommendation: 'Add Liveness Detection',
                priority: 'high',
                mrrIncrease: '$4,950',
                complianceRule: 'RBI Enhanced KYC Guidelines 2024',
                deadline: '2024-06-01'
              }
            ],
            potentialMrrIncrease: '$4,950'
          },
          {
            client: 'CRED',
            complianceIssues: 3,
            missingServices: ['Liveness', 'Face Match'],
            currentMrr: 8000,
            recommendations: [
              {
                recommendation: 'Add Liveness Detection',
                priority: 'high',
                mrrIncrease: '$3,000',
                complianceRule: 'RBI Enhanced KYC Guidelines 2024',
                deadline: '2024-06-01'
              },
              {
                recommendation: 'Upgrade to Advanced Compliance Package',
                priority: 'critical',
                mrrIncrease: '$5,000',
                complianceRule: 'RBI Enhanced KYC Guidelines 2024',
                deadline: '2024-06-01'
              }
            ],
            potentialMrrIncrease: '$8,000'
          },
          {
            client: 'PolicyBazaar',
            complianceIssues: 3,
            missingServices: ['Liveness', 'Face Match'],
            currentMrr: 12000,
            recommendations: [
              {
                recommendation: 'Add Liveness Detection',
                priority: 'high',
                mrrIncrease: '$4,950',
                complianceRule: 'RBI Enhanced KYC Guidelines 2024',
                deadline: '2024-06-01'
              },
              {
                recommendation: 'Add Face Match',
                priority: 'high',
                mrrIncrease: '$6,600',
                complianceRule: 'IRDAI Customer Verification Update',
                deadline: '2024-05-15'
              }
            ],
            potentialMrrIncrease: '$11,550'
          },
          {
            client: 'Paytm',
            complianceIssues: 1,
            missingServices: ['Face Match'],
            currentMrr: 30000,
            recommendations: [
              {
                recommendation: 'Add Face Match',
                priority: 'high',
                mrrIncrease: '$7,800',
                complianceRule: 'SEBI Demat Account Opening Rules',
                deadline: '2024-07-01'
              },
              {
                recommendation: 'Add Face Match for complete coverage',
                priority: 'medium',
                mrrIncrease: '$15,600',
                complianceRule: 'Enterprise compliance requirement',
                deadline: '2024-09-01'
              }
            ],
            potentialMrrIncrease: '$23,400'
          },
          {
            client: 'BankBazaar',
            complianceIssues: 3,
            missingServices: ['Liveness', 'Face Match'],
            currentMrr: 5000,
            recommendations: [
              {
                recommendation: 'Add Liveness Detection',
                priority: 'high',
                mrrIncrease: '$1,500',
                complianceRule: 'RBI Enhanced KYC Guidelines 2024',
                deadline: '2024-06-01'
              },
              {
                recommendation: 'Upgrade to Advanced Compliance Package',
                priority: 'critical',
                mrrIncrease: '$2,500',
                complianceRule: 'RBI Enhanced KYC Guidelines 2024',
                deadline: '2024-06-01'
              }
            ],
            potentialMrrIncrease: '$4,000'
          },
          {
            client: 'Acko',
            complianceIssues: 1,
            missingServices: ['Liveness'],
            currentMrr: 7000,
            recommendations: [
              {
                recommendation: 'Add Liveness Detection',
                priority: 'medium',
                mrrIncrease: '$3,000',
                complianceRule: 'RBI Enhanced KYC Guidelines 2024',
                deadline: '2024-06-01'
              }
            ],
            potentialMrrIncrease: '$3,000'
          }
        ]
      });

      setLoading(false);
    } catch (err) {
      setError('Failed to load compliance impact data. Please try again.');
      setLoading(false);
    }
  };

  const getPriorityColor = (priority) => {
    switch (priority) {
      case 'critical':
        return 'bg-red-100 text-red-700 border-red-300';
      case 'high':
        return 'bg-orange-100 text-orange-700 border-orange-300';
      case 'medium':
        return 'bg-yellow-100 text-yellow-700 border-yellow-300';
      default:
        return 'bg-gray-100 text-gray-700 border-gray-300';
    }
  };

  const getPriorityIcon = (priority) => {
    switch (priority) {
      case 'critical':
        return <XCircle className="text-red-600" size={18} />;
      case 'high':
        return <AlertTriangle className="text-orange-600" size={18} />;
      default:
        return <CheckCircle2 className="text-yellow-600" size={18} />;
    }
  };

  const filteredClients = data?.clientImpact?.filter(client => {
    if (filter === 'all') return true;
    if (filter === 'high-value') {
      const value = parseInt(client.potentialMrrIncrease.replace(/[$,]/g, ''));
      return value > 5000;
    }
    if (filter === 'critical') {
      return client.recommendations.some(r => r.priority === 'critical');
    }
    return true;
  }) || [];

  if (loading) {
    return <LoadingSpinner fullScreen />;
  }

  return (
    <div>
      <Header
        title="Client Intelligence"
        subtitle="Compliance-driven revenue opportunities"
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

      {/* Overview Stats */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        <div className="bg-gradient-to-br from-blue-500 to-blue-600 rounded-xl p-6 text-white shadow-lg">
          <div className="flex items-center justify-between mb-3">
            <Shield size={28} className="opacity-80" />
            <span className="text-3xl font-bold">{data?.overview.impactedClients}</span>
          </div>
          <p className="text-blue-100 text-sm font-medium mb-1">Clients Impacted</p>
          <p className="text-xs text-blue-200">Out of {data?.overview.totalClients} total clients</p>
        </div>

        <div className="bg-gradient-to-br from-orange-500 to-orange-600 rounded-xl p-6 text-white shadow-lg">
          <div className="flex items-center justify-between mb-3">
            <AlertTriangle size={28} className="opacity-80" />
            <span className="text-3xl font-bold">{data?.overview.complianceChanges}</span>
          </div>
          <p className="text-orange-100 text-sm font-medium mb-1">Compliance Changes</p>
          <p className="text-xs text-orange-200">Active regulatory updates</p>
        </div>

        <div className="bg-gradient-to-br from-green-500 to-green-600 rounded-xl p-6 text-white shadow-lg">
          <div className="flex items-center justify-between mb-3">
            <DollarSign size={28} className="opacity-80" />
            <span className="text-3xl font-bold">{data?.overview.potentialMrrIncrease}</span>
          </div>
          <p className="text-green-100 text-sm font-medium mb-1">Revenue Opportunity</p>
          <p className="text-xs text-green-200">Potential MRR increase</p>
        </div>

        <div className="bg-gradient-to-br from-purple-500 to-purple-600 rounded-xl p-6 text-white shadow-lg">
          <div className="flex items-center justify-between mb-3">
            <TrendingUp size={28} className="opacity-80" />
            <span className="text-3xl font-bold">{data?.overview.totalRecommendations}</span>
          </div>
          <p className="text-purple-100 text-sm font-medium mb-1">Recommendations</p>
          <p className="text-xs text-purple-200">Upsell opportunities</p>
        </div>
      </div>

      {/* Filters */}
      <div className="flex items-center justify-between mb-6">
        <div className="flex space-x-2">
          <button
            onClick={() => setFilter('all')}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
              filter === 'all'
                ? 'bg-primary-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            All Clients ({data?.clientImpact.length})
          </button>
          <button
            onClick={() => setFilter('high-value')}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
              filter === 'high-value'
                ? 'bg-primary-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            High Value (>$5K)
          </button>
          <button
            onClick={() => setFilter('critical')}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-colors ${
              filter === 'critical'
                ? 'bg-primary-600 text-white'
                : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
            }`}
          >
            Critical Priority
          </button>
        </div>

        <p className="text-sm text-gray-600">
          Showing <span className="font-semibold">{filteredClients.length}</span> opportunities
        </p>
      </div>

      {/* Client Opportunity Cards */}
      <div className="space-y-4">
        {filteredClients.map((client) => {
          const mrrValue = parseInt(client.potentialMrrIncrease.replace(/[$,]/g, ''));
          const isHighValue = mrrValue > 10000;
          const hasCritical = client.recommendations.some(r => r.priority === 'critical');

          return (
            <div
              key={client.client}
              className={`card p-6 hover:shadow-xl transition-all ${
                isHighValue ? 'ring-2 ring-green-500 ring-opacity-50' : ''
              }`}
            >
              {/* Header */}
              <div className="flex items-start justify-between mb-4">
                <div className="flex-1">
                  <div className="flex items-center space-x-3 mb-2">
                    <h3 className="text-2xl font-bold text-gray-900">{client.client}</h3>
                    {isHighValue && (
                      <span className="px-3 py-1 bg-green-100 text-green-700 border border-green-300 rounded-full text-xs font-bold flex items-center space-x-1">
                        <DollarSign size={14} />
                        <span>HIGH VALUE</span>
                      </span>
                    )}
                    {hasCritical && (
                      <span className="px-3 py-1 bg-red-100 text-red-700 border border-red-300 rounded-full text-xs font-bold flex items-center space-x-1">
                        <AlertTriangle size={14} />
                        <span>CRITICAL</span>
                      </span>
                    )}
                  </div>
                  <div className="flex items-center space-x-4 text-sm text-gray-600">
                    <span className="flex items-center space-x-1">
                      <AlertTriangle size={16} />
                      <span>{client.complianceIssues} compliance issues</span>
                    </span>
                    <span className="flex items-center space-x-1">
                      <XCircle size={16} />
                      <span>Missing: {client.missingServices.join(', ')}</span>
                    </span>
                    <span className="flex items-center space-x-1">
                      <DollarSign size={16} />
                      <span>Current MRR: ${client.currentMrr.toLocaleString()}</span>
                    </span>
                  </div>
                </div>

                <div className="text-right">
                  <div className="text-sm text-gray-600 mb-1">Potential Revenue</div>
                  <div className="text-3xl font-bold text-green-600">
                    {client.potentialMrrIncrease}
                  </div>
                  <div className="text-xs text-gray-500 mt-1">
                    {((mrrValue / client.currentMrr) * 100).toFixed(0)}% increase
                  </div>
                </div>
              </div>

              {/* Recommendations */}
              <div className="space-y-3">
                {client.recommendations.map((rec, idx) => (
                  <div
                    key={idx}
                    className={`border-l-4 ${
                      rec.priority === 'critical' ? 'border-red-500' :
                      rec.priority === 'high' ? 'border-orange-500' :
                      'border-yellow-500'
                    } bg-gray-50 p-4 rounded-r-lg`}
                  >
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <div className="flex items-center space-x-2 mb-2">
                          {getPriorityIcon(rec.priority)}
                          <span className={`px-2 py-0.5 rounded text-xs font-bold border ${getPriorityColor(rec.priority)}`}>
                            {rec.priority.toUpperCase()}
                          </span>
                          <span className="text-sm font-semibold text-gray-900">
                            {rec.recommendation}
                          </span>
                        </div>

                        <div className="ml-6 space-y-1">
                          <p className="text-sm text-gray-700">
                            <span className="font-medium">Compliance:</span> {rec.complianceRule}
                          </p>
                          <div className="flex items-center space-x-4 text-sm">
                            <span className="flex items-center space-x-1 text-gray-600">
                              <Clock size={14} />
                              <span>Deadline: {rec.deadline}</span>
                            </span>
                            <span className="flex items-center space-x-1 text-green-600 font-semibold">
                              <ArrowUpRight size={14} />
                              <span>+{rec.mrrIncrease} MRR</span>
                            </span>
                          </div>
                        </div>
                      </div>

                      <button className="btn-primary ml-4">
                        Take Action
                      </button>
                    </div>
                  </div>
                ))}
              </div>

              {/* Quick Actions */}
              <div className="mt-4 pt-4 border-t flex items-center justify-between">
                <div className="flex space-x-2">
                  <button className="px-3 py-1.5 text-sm bg-blue-50 text-blue-700 rounded-lg hover:bg-blue-100 transition-colors">
                    View Client Profile
                  </button>
                  <button className="px-3 py-1.5 text-sm bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors">
                    Schedule Meeting
                  </button>
                </div>
                <div className="text-sm text-gray-500">
                  {client.recommendations.length} {client.recommendations.length === 1 ? 'opportunity' : 'opportunities'}
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Summary Banner */}
      <div className="mt-8 bg-gradient-to-r from-primary-600 to-purple-600 rounded-xl p-6 text-white">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-xl font-bold mb-2">Total Revenue Opportunity</h3>
            <p className="text-blue-100 text-sm">
              By addressing these compliance requirements, you can generate an additional{' '}
              <span className="font-bold">{data?.overview.potentialMrrIncrease}</span> in monthly recurring revenue
            </p>
          </div>
          <button className="bg-white text-primary-600 px-6 py-3 rounded-lg font-bold hover:bg-blue-50 transition-colors">
            Generate Action Plan
          </button>
        </div>
      </div>
    </div>
  );
};

export default ClientIntelligenceCompliance;
