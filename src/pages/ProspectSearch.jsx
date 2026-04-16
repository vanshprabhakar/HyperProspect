import React, { useState } from 'react';
import Header from '../components/Header';
import SearchBar from '../components/SearchBar';
import SectionCard from '../components/SectionCard';
import ScoreBadge from '../components/ScoreBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import { Building2, MapPin, Users, DollarSign, Filter } from 'lucide-react';

const ProspectSearch = () => {
  const [loading, setLoading] = useState(false);
  const [showFilters, setShowFilters] = useState(false);
  const [results, setResults] = useState([
    {
      id: 1,
      company: 'Acme Financial',
      industry: 'Financial Services',
      location: 'San Francisco, CA',
      employees: '500-1000',
      revenue: '$50M-$100M',
      score: 92,
      signals: ['Funding', 'Hiring'],
      description: 'Leading provider of digital banking solutions for enterprises.',
    },
    {
      id: 2,
      company: 'TechCore Systems',
      industry: 'Technology',
      location: 'Austin, TX',
      employees: '200-500',
      revenue: '$20M-$50M',
      score: 88,
      signals: ['Hiring', 'News'],
      description: 'Enterprise software company specializing in machine learning infrastructure.',
    },
    {
      id: 3,
      company: 'DataFlow Inc',
      industry: 'Data Analytics',
      location: 'New York, NY',
      employees: '100-200',
      revenue: '$10M-$20M',
      score: 85,
      signals: ['News'],
      description: 'Analytics platform for Fortune 500 companies.',
    },
  ]);

  const [filters, setFilters] = useState({
    industry: '',
    location: '',
    employees: '',
    revenue: '',
    minScore: 0,
  });

  const handleSearch = async (query) => {
    setLoading(true);
    // Simulate API call
    await new Promise(resolve => setTimeout(resolve, 800));
    setLoading(false);
  };

  return (
    <div>
      <Header
        title="Prospect Search"
        subtitle="Find and filter companies matching your ideal customer profile"
        action={
          <button className="btn-primary">
            Save Search
          </button>
        }
      />

      {/* Search Bar */}
      <div className="mb-6">
        <SearchBar onSearch={handleSearch} />
      </div>

      {/* Filters Toggle */}
      <div className="mb-6">
        <button
          onClick={() => setShowFilters(!showFilters)}
          className="flex items-center space-x-2 text-gray-700 hover:text-gray-900"
        >
          <Filter size={18} />
          <span className="font-medium">{showFilters ? 'Hide' : 'Show'} Filters</span>
        </button>
      </div>

      {/* Filters Panel */}
      {showFilters && (
        <div className="card p-6 mb-6">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Industry</label>
              <select
                value={filters.industry}
                onChange={(e) => setFilters({ ...filters, industry: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
              >
                <option value="">All Industries</option>
                <option value="technology">Technology</option>
                <option value="financial">Financial Services</option>
                <option value="healthcare">Healthcare</option>
                <option value="retail">Retail</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Location</label>
              <select
                value={filters.location}
                onChange={(e) => setFilters({ ...filters, location: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
              >
                <option value="">All Locations</option>
                <option value="sf">San Francisco Bay Area</option>
                <option value="ny">New York</option>
                <option value="austin">Austin</option>
                <option value="boston">Boston</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Company Size</label>
              <select
                value={filters.employees}
                onChange={(e) => setFilters({ ...filters, employees: e.target.value })}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
              >
                <option value="">All Sizes</option>
                <option value="1-50">1-50 employees</option>
                <option value="51-200">51-200 employees</option>
                <option value="201-500">201-500 employees</option>
                <option value="501+">501+ employees</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">Min Score</label>
              <input
                type="number"
                value={filters.minScore}
                onChange={(e) => setFilters({ ...filters, minScore: e.target.value })}
                min="0"
                max="100"
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
                placeholder="0"
              />
            </div>
          </div>

          <div className="flex justify-end space-x-3 mt-4">
            <button
              onClick={() => setFilters({ industry: '', location: '', employees: '', revenue: '', minScore: 0 })}
              className="btn-secondary"
            >
              Clear Filters
            </button>
            <button className="btn-primary">
              Apply Filters
            </button>
          </div>
        </div>
      )}

      {/* Results */}
      {loading ? (
        <div className="flex justify-center py-12">
          <LoadingSpinner size="lg" />
        </div>
      ) : (
        <div className="space-y-4">
          <div className="flex items-center justify-between mb-4">
            <p className="text-gray-600">
              <span className="font-semibold text-gray-900">{results.length}</span> companies found
            </p>
            <select className="px-3 py-2 border border-gray-300 rounded-lg text-sm">
              <option>Sort by: Score (High to Low)</option>
              <option>Sort by: Score (Low to High)</option>
              <option>Sort by: Company Name</option>
              <option>Sort by: Recent Activity</option>
            </select>
          </div>

          {results.map((prospect) => (
            <div key={prospect.id} className="card p-6 hover:shadow-md transition-shadow cursor-pointer">
              <div className="flex items-start justify-between mb-4">
                <div className="flex-1">
                  <div className="flex items-center space-x-3 mb-2">
                    <h3 className="text-xl font-semibold text-gray-900">{prospect.company}</h3>
                    <ScoreBadge score={prospect.score} />
                  </div>
                  <p className="text-gray-600 mb-3">{prospect.description}</p>
                  <div className="flex flex-wrap gap-4 text-sm text-gray-600">
                    <div className="flex items-center space-x-1">
                      <Building2 size={16} />
                      <span>{prospect.industry}</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <MapPin size={16} />
                      <span>{prospect.location}</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <Users size={16} />
                      <span>{prospect.employees} employees</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <DollarSign size={16} />
                      <span>{prospect.revenue} revenue</span>
                    </div>
                  </div>
                </div>
                <div className="flex flex-col space-y-2">
                  <button className="btn-primary">
                    View Profile
                  </button>
                  <button className="btn-secondary">
                    Save
                  </button>
                </div>
              </div>

              {prospect.signals.length > 0 && (
                <div className="flex items-center space-x-2 pt-4 border-t">
                  <span className="text-sm font-medium text-gray-700">Active Signals:</span>
                  <div className="flex gap-2">
                    {prospect.signals.map((signal, idx) => (
                      <span
                        key={idx}
                        className="px-2 py-1 bg-primary-50 text-primary-700 text-xs rounded-full font-medium"
                      >
                        {signal}
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default ProspectSearch;
