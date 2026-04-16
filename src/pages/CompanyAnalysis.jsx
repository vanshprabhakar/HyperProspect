import React, { useState } from 'react';
import { analyzeCompany } from '../services/analysisService';
import {
  Search,
  Globe,
  TrendingUp,
  AlertCircle,
  CheckCircle,
  Copy,
  Mail,
  User,
  Building2,
  Newspaper,
  Target
} from 'lucide-react';

const CompanyAnalysis = () => {
  const [companyName, setCompanyName] = useState('');
  const [website, setWebsite] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleAnalyze = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await analyzeCompany(companyName, website);

      if (response.success || response.status === 'partial') {
        setResult(response);
      } else {
        setError(response.error || 'Analysis failed');
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const copyToClipboard = (text) => {
    navigator.clipboard.writeText(text);
    // Could add toast notification here
  };

  const getSignalColor = (type) => {
    const colors = {
      funding: 'bg-green-100 text-green-700 border-green-300',
      hiring: 'bg-blue-100 text-blue-700 border-blue-300',
      expansion: 'bg-purple-100 text-purple-700 border-purple-300',
      risk: 'bg-red-100 text-red-700 border-red-300'
    };
    return colors[type] || 'bg-gray-100 text-gray-700 border-gray-300';
  };

  return (
    <div className="max-w-6xl mx-auto p-8">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">
          Company Intelligence Analysis
        </h1>
        <p className="text-gray-600">
          Real-time company analysis powered by AI and live data sources
        </p>
      </div>

      {/* Search Form */}
      <div className="card p-6 mb-8">
        <form onSubmit={handleAnalyze}>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Company Name
              </label>
              <div className="relative">
                <Building2 className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" size={20} />
                <input
                  type="text"
                  value={companyName}
                  onChange={(e) => setCompanyName(e.target.value)}
                  placeholder="e.g., Razorpay"
                  className="w-full pl-10 pr-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
                  required
                />
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Website URL
              </label>
              <div className="relative">
                <Globe className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" size={20} />
                <input
                  type="url"
                  value={website}
                  onChange={(e) => setWebsite(e.target.value)}
                  placeholder="e.g., https://razorpay.com"
                  className="w-full pl-10 pr-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
                  required
                />
              </div>
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full btn-primary flex items-center justify-center space-x-2"
          >
            {loading ? (
              <>
                <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin" />
                <span>Analyzing... (this may take 10-30 seconds)</span>
              </>
            ) : (
              <>
                <Search size={20} />
                <span>Analyze Company</span>
              </>
            )}
          </button>
        </form>
      </div>

      {/* Error Message */}
      {error && (
        <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-8 flex items-start space-x-3">
          <AlertCircle className="text-red-600 flex-shrink-0 mt-0.5" size={20} />
          <div>
            <p className="text-red-800 font-medium">Analysis Error</p>
            <p className="text-red-700 text-sm">{error}</p>
          </div>
        </div>
      )}

      {/* Results */}
      {result && result.data && (
        <div className="space-y-6">
          {/* Status Banner */}
          {result.status === 'partial' && (
            <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 flex items-start space-x-3">
              <AlertCircle className="text-yellow-600 flex-shrink-0 mt-0.5" size={20} />
              <div>
                <p className="text-yellow-800 font-medium">Partial Data Available</p>
                <p className="text-yellow-700 text-sm">
                  Some data sources were unavailable, but analysis was completed with available information.
                </p>
              </div>
            </div>
          )}

          {/* Company Overview */}
          <div className="card p-6">
            <div className="flex items-start justify-between mb-4">
              <div>
                <h2 className="text-2xl font-bold text-gray-900 mb-1">
                  {result.data.company_name}
                </h2>
                <p className="text-gray-600">
                  Industry: <span className="font-semibold capitalize">{result.data.industry}</span>
                </p>
              </div>
              <span className="px-3 py-1 bg-green-100 text-green-700 border border-green-300 rounded-full text-sm font-medium">
                Active
              </span>
            </div>

            {result.data.ai_analysis.summary && (
              <p className="text-gray-700 leading-relaxed mb-4">
                {result.data.ai_analysis.summary}
              </p>
            )}

            <div className="text-xs text-gray-500">
              Analyzed: {new Date(result.data.timestamp).toLocaleString()}
            </div>
          </div>

          {/* AI Analysis */}
          {result.data.ai_analysis && (
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {/* Pain Points */}
              {result.data.ai_analysis.pain_points && (
                <div className="card p-6">
                  <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center space-x-2">
                    <Target size={20} className="text-primary-600" />
                    <span>Key Pain Points</span>
                  </h3>
                  <ul className="space-y-2">
                    {result.data.ai_analysis.pain_points.map((point, idx) => (
                      <li key={idx} className="flex items-start space-x-2">
                        <span className="w-1.5 h-1.5 bg-primary-600 rounded-full mt-2 flex-shrink-0" />
                        <span className="text-gray-700">{point}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              {/* Opportunity */}
              {result.data.ai_analysis.opportunity && (
                <div className="card p-6">
                  <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center space-x-2">
                    <TrendingUp size={20} className="text-green-600" />
                    <span>Sales Opportunity</span>
                  </h3>
                  <p className="text-gray-700">{result.data.ai_analysis.opportunity}</p>
                  {result.data.ai_analysis.deal_potential && (
                    <div className="mt-4 p-3 bg-green-50 rounded-lg">
                      <p className="text-sm text-gray-600">Estimated Deal Value</p>
                      <p className="text-lg font-bold text-green-700">
                        {result.data.ai_analysis.deal_potential}
                      </p>
                    </div>
                  )}
                </div>
              )}
            </div>
          )}

          {/* Signals */}
          {result.data.signals && result.data.signals.length > 0 && (
            <div className="card p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">
                Detected Signals ({result.data.signals.length})
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                {result.data.signals.map((signal, idx) => (
                  <div
                    key={idx}
                    className={`p-4 rounded-lg border ${getSignalColor(signal.type)}`}
                  >
                    <div className="flex items-start justify-between mb-2">
                      <span className="font-semibold capitalize">{signal.type}</span>
                      <span className="text-xs">
                        {Math.round(signal.confidence * 100)}% confidence
                      </span>
                    </div>
                    <p className="text-sm">{signal.description}</p>
                    <p className="text-xs mt-1 opacity-75">{signal.source}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* News Articles */}
          {result.data.news_articles && result.data.news_articles.length > 0 && (
            <div className="card p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center space-x-2">
                <Newspaper size={20} className="text-gray-600" />
                <span>Recent News ({result.data.news_articles.length})</span>
              </h3>
              <div className="space-y-3">
                {result.data.news_articles.slice(0, 5).map((article, idx) => (
                  <div key={idx} className="pb-3 border-b last:border-b-0">
                    <h4 className="font-medium text-gray-900 mb-1">{article.title}</h4>
                    <p className="text-sm text-gray-600 mb-2">{article.summary}</p>
                    <div className="flex items-center justify-between text-xs text-gray-500">
                      <span>{article.source}</span>
                      <a
                        href={article.link}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="text-primary-600 hover:text-primary-700"
                      >
                        Read more →
                      </a>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Sales Outreach */}
          {result.data.ai_analysis.opening_line && (
            <div className="card p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center space-x-2">
                <Mail size={20} className="text-primary-600" />
                <span>AI-Generated Opening Line</span>
              </h3>

              {result.data.ai_analysis.contact_recommendation && (
                <div className="mb-4 p-3 bg-blue-50 rounded-lg flex items-center space-x-2">
                  <User size={18} className="text-blue-600" />
                  <div>
                    <p className="text-sm text-gray-600">Best Contact</p>
                    <p className="font-medium text-gray-900">
                      {result.data.ai_analysis.contact_recommendation}
                    </p>
                  </div>
                </div>
              )}

              <div className="relative">
                <textarea
                  value={result.data.ai_analysis.opening_line}
                  onChange={(e) => {
                    const newResult = { ...result };
                    newResult.data.ai_analysis.opening_line = e.target.value;
                    setResult(newResult);
                  }}
                  rows={4}
                  className="w-full p-4 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 resize-none"
                />
                <button
                  onClick={() => copyToClipboard(result.data.ai_analysis.opening_line)}
                  className="absolute top-3 right-3 p-2 text-gray-600 hover:text-primary-600 transition-colors"
                  title="Copy to clipboard"
                >
                  <Copy size={18} />
                </button>
              </div>

              <div className="mt-3 flex space-x-3">
                <button className="btn-primary flex items-center space-x-2">
                  <Mail size={18} />
                  <span>Open in Mail</span>
                </button>
                <button
                  onClick={() => copyToClipboard(result.data.ai_analysis.opening_line)}
                  className="btn-secondary flex items-center space-x-2"
                >
                  <Copy size={18} />
                  <span>Copy to Clipboard</span>
                </button>
              </div>

              <p className="mt-3 text-xs text-gray-500">
                ✨ AI-generated based on latest news and company signals. Edit as needed.
              </p>
            </div>
          )}

          {/* Errors/Warnings */}
          {result.data.errors && result.data.errors.length > 0 && (
            <details className="card p-4">
              <summary className="cursor-pointer text-sm font-medium text-gray-700 hover:text-gray-900">
                View Data Source Issues ({result.data.errors.length})
              </summary>
              <ul className="mt-3 space-y-1 text-sm text-gray-600">
                {result.data.errors.map((err, idx) => (
                  <li key={idx} className="flex items-start space-x-2">
                    <AlertCircle size={14} className="text-yellow-600 mt-0.5 flex-shrink-0" />
                    <span>{err}</span>
                  </li>
                ))}
              </ul>
            </details>
          )}
        </div>
      )}
    </div>
  );
};

export default CompanyAnalysis;
