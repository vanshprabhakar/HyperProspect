import React, { useState } from 'react';
import { Send, Sparkles, X } from 'lucide-react';

const EmailEditor = ({ prospect, onClose, onSend }) => {
  const [email, setEmail] = useState({
    subject: `Partnership opportunity with ${prospect?.company || 'your company'}`,
    body: '',
  });
  const [loading, setLoading] = useState(false);

  const generateAIEmail = async () => {
    setLoading(true);
    // Simulate AI generation
    setTimeout(() => {
      setEmail({
        ...email,
        body: `Hi ${prospect?.name || 'there'},\n\nI noticed ${prospect?.company || 'your company'} recently ${prospect?.signal || 'made some exciting moves'}. I wanted to reach out because I think there's a strong synergy between what you're building and our solutions.\n\nWould you be open to a brief conversation to explore how we might work together?\n\nBest regards,\n[Your name]`,
      });
      setLoading(false);
    }, 1000);
  };

  const handleSend = () => {
    if (onSend) onSend(email);
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div className="bg-white rounded-lg shadow-xl w-full max-w-2xl">
        <div className="flex items-center justify-between p-6 border-b">
          <h3 className="text-xl font-semibold text-gray-900">Compose Email</h3>
          <button onClick={onClose} className="p-1 hover:bg-gray-100 rounded">
            <X size={20} />
          </button>
        </div>

        <div className="p-6 space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">To</label>
            <input
              type="email"
              value={prospect?.email || ''}
              disabled
              className="w-full px-4 py-2 border border-gray-300 rounded-lg bg-gray-50"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Subject</label>
            <input
              type="text"
              value={email.subject}
              onChange={(e) => setEmail({ ...email, subject: e.target.value })}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
            />
          </div>

          <div>
            <div className="flex items-center justify-between mb-2">
              <label className="block text-sm font-medium text-gray-700">Message</label>
              <button
                onClick={generateAIEmail}
                disabled={loading}
                className="text-primary-600 hover:text-primary-700 text-sm font-medium flex items-center space-x-1"
              >
                <Sparkles size={16} />
                <span>{loading ? 'Generating...' : 'Generate with AI'}</span>
              </button>
            </div>
            <textarea
              value={email.body}
              onChange={(e) => setEmail({ ...email, body: e.target.value })}
              rows={10}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500"
              placeholder="Write your message here..."
            />
          </div>
        </div>

        <div className="flex items-center justify-end space-x-3 p-6 border-t bg-gray-50">
          <button onClick={onClose} className="btn-secondary">
            Cancel
          </button>
          <button onClick={handleSend} className="btn-primary flex items-center space-x-2">
            <Send size={18} />
            <span>Send Email</span>
          </button>
        </div>
      </div>
    </div>
  );
};

export default EmailEditor;
