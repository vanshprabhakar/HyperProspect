import React from 'react';
import { ChevronRight, TrendingUp, Briefcase, DollarSign, Users } from 'lucide-react';
import ScoreBadge from './ScoreBadge';

const SignalCard = ({ signal }) => {
  const getSignalIcon = (type) => {
    switch (type) {
      case 'funding':
        return <DollarSign size={16} className="text-green-600" />;
      case 'hiring':
        return <Briefcase size={16} className="text-blue-600" />;
      case 'news':
        return <TrendingUp size={16} className="text-purple-600" />;
      default:
        return <Users size={16} className="text-gray-600" />;
    }
  };

  const getSignalColor = (type) => {
    switch (type) {
      case 'funding':
        return 'bg-green-50 text-green-700 border-green-200';
      case 'hiring':
        return 'bg-blue-50 text-blue-700 border-blue-200';
      case 'news':
        return 'bg-purple-50 text-purple-700 border-purple-200';
      default:
        return 'bg-gray-50 text-gray-700 border-gray-200';
    }
  };

  return (
    <div className="card p-5 hover:shadow-md transition-shadow cursor-pointer">
      <div className="flex items-start justify-between mb-3">
        <div className="flex-1">
          <div className="flex items-center space-x-2 mb-2">
            <h4 className="font-semibold text-gray-900">{signal.company}</h4>
            {signal.priority && <ScoreBadge score={signal.priority} type="priority" />}
          </div>
          <p className="text-sm text-gray-600">{signal.industry}</p>
        </div>
        <div className={`px-3 py-1 rounded-full text-xs font-medium border flex items-center space-x-1 ${getSignalColor(signal.type)}`}>
          {getSignalIcon(signal.type)}
          <span className="capitalize">{signal.type}</span>
        </div>
      </div>

      <div className="mb-3">
        <h5 className="font-medium text-gray-900 mb-1">{signal.title}</h5>
        <p className="text-sm text-gray-600 line-clamp-2">{signal.description}</p>
      </div>

      <div className="flex items-center justify-between text-sm">
        <span className="text-gray-500">{signal.timestamp}</span>
        <button className="text-primary-600 hover:text-primary-700 font-medium flex items-center space-x-1">
          <span>View Company Profile</span>
          <ChevronRight size={16} />
        </button>
      </div>
    </div>
  );
};

export default SignalCard;
