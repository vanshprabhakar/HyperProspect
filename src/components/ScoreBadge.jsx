import React from 'react';

const ScoreBadge = ({ score, type = 'default', size = 'md' }) => {
  const getColor = () => {
    if (type === 'priority') {
      if (score === 'High') return 'bg-red-100 text-red-700 border-red-200';
      if (score === 'Medium') return 'bg-yellow-100 text-yellow-700 border-yellow-200';
      return 'bg-gray-100 text-gray-700 border-gray-200';
    }

    // Numeric score (0-100)
    const numScore = typeof score === 'number' ? score : parseInt(score);
    if (numScore >= 80) return 'bg-green-100 text-green-700 border-green-200';
    if (numScore >= 60) return 'bg-blue-100 text-blue-700 border-blue-200';
    if (numScore >= 40) return 'bg-yellow-100 text-yellow-700 border-yellow-200';
    return 'bg-red-100 text-red-700 border-red-200';
  };

  const sizeClasses = {
    sm: 'px-2 py-0.5 text-xs',
    md: 'px-2.5 py-1 text-xs',
    lg: 'px-3 py-1.5 text-sm',
  };

  return (
    <span className={`inline-flex items-center rounded-full font-medium border ${getColor()} ${sizeClasses[size]}`}>
      {score}
    </span>
  );
};

export default ScoreBadge;
