import React from 'react';
import { TrendingUp, TrendingDown, Minus } from 'lucide-react';

const ClientImpactCard = ({ client }) => {
  const getTrendIcon = (trend) => {
    if (trend === 'up') return <TrendingUp size={16} className="text-green-600" />;
    if (trend === 'down') return <TrendingDown size={16} className="text-red-600" />;
    return <Minus size={16} className="text-gray-600" />;
  };

  const getTrendColor = (trend) => {
    if (trend === 'up') return 'text-green-600 bg-green-50';
    if (trend === 'down') return 'text-red-600 bg-red-50';
    return 'text-gray-600 bg-gray-50';
  };

  return (
    <div className="card p-5 hover:shadow-md transition-shadow">
      <div className="flex items-start justify-between mb-4">
        <div>
          <h4 className="font-semibold text-gray-900 mb-1">{client.name}</h4>
          <p className="text-sm text-gray-600">{client.industry}</p>
        </div>
        <div className={`px-2 py-1 rounded flex items-center space-x-1 ${getTrendColor(client.trend)}`}>
          {getTrendIcon(client.trend)}
          <span className="text-sm font-medium">{client.change}</span>
        </div>
      </div>

      <div className="grid grid-cols-2 gap-4 mb-4">
        <div>
          <p className="text-sm text-gray-600 mb-1">ARR</p>
          <p className="text-lg font-semibold text-gray-900">{client.arr}</p>
        </div>
        <div>
          <p className="text-sm text-gray-600 mb-1">Health Score</p>
          <p className="text-lg font-semibold text-gray-900">{client.healthScore}</p>
        </div>
      </div>

      <div className="space-y-2">
        <div className="flex items-center justify-between text-sm">
          <span className="text-gray-600">Engagement</span>
          <span className="font-medium text-gray-900">{client.engagement}%</span>
        </div>
        <div className="w-full bg-gray-200 rounded-full h-2">
          <div
            className="bg-primary-600 h-2 rounded-full"
            style={{ width: `${client.engagement}%` }}
          />
        </div>
      </div>

      {client.alerts && client.alerts.length > 0 && (
        <div className="mt-4 pt-4 border-t">
          <p className="text-sm font-medium text-gray-900 mb-2">Recent Activity</p>
          <ul className="space-y-1">
            {client.alerts.map((alert, index) => (
              <li key={index} className="text-sm text-gray-600 flex items-start">
                <span className="w-1.5 h-1.5 bg-primary-600 rounded-full mt-1.5 mr-2 flex-shrink-0" />
                {alert}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default ClientImpactCard;
