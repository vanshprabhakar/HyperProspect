import React from 'react';
import { ChevronRight } from 'lucide-react';

const SectionCard = ({ title, children, action, className = '' }) => {
  return (
    <div className={`card p-6 ${className}`}>
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold text-gray-900">{title}</h3>
        {action && (
          <button className="text-primary-600 hover:text-primary-700 text-sm font-medium flex items-center space-x-1">
            <span>{action}</span>
            <ChevronRight size={16} />
          </button>
        )}
      </div>
      <div>{children}</div>
    </div>
  );
};

export default SectionCard;
