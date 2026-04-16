import React, { useState } from 'react';
import Header from '../components/Header';
import SectionCard from '../components/SectionCard';
import SignalCard from '../components/SignalCard';
import ScoreBadge from '../components/ScoreBadge';
import EmailEditor from '../components/EmailEditor';
import { Building2, MapPin, Users, DollarSign, Globe, Linkedin, Twitter, Mail } from 'lucide-react';

const ProspectProfile = () => {
  const [showEmailEditor, setShowEmailEditor] = useState(false);

  const company = {
    name: 'Acme Financial',
    industry: 'Financial Services',
    location: 'San Francisco, CA',
    employees: '500-1000',
    revenue: '$50M-$100M',
    score: 92,
    description: 'Leading provider of digital banking solutions for enterprises. Specializing in core banking systems, payment processing, and financial technology infrastructure.',
    website: 'acmefinancial.com',
    linkedin: 'linkedin.com/company/acme-financial',
    founded: '2015',
  };

  const contacts = [
    {
      name: 'Sarah Johnson',
      title: 'VP of Engineering',
      email: 'sarah.johnson@acmefinancial.com',
      linkedin: 'linkedin.com/in/sarahjohnson',
    },
    {
      name: 'Michael Chen',
      title: 'CTO',
      email: 'michael.chen@acmefinancial.com',
      linkedin: 'linkedin.com/in/michaelchen',
    },
    {
      name: 'Emily Rodriguez',
      title: 'Head of Product',
      email: 'emily.rodriguez@acmefinancial.com',
      linkedin: 'linkedin.com/in/emilyrodriguez',
    },
  ];

  const signals = [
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
      company: 'Acme Financial',
      industry: 'Financial Services',
      type: 'hiring',
      priority: 'High',
      title: 'Hiring 10+ engineering positions',
      description: 'Expanding engineering team with focus on cloud infrastructure and security.',
      timestamp: '1 day ago',
    },
  ];

  const handleSendEmail = (email) => {
    console.log('Sending email:', email);
    setShowEmailEditor(false);
    // API call would go here
  };

  return (
    <div>
      <Header
        title={company.name}
        subtitle={`${company.industry} • ${company.location}`}
        action={
          <div className="flex space-x-3">
            <button className="btn-secondary">
              Save to List
            </button>
            <button
              onClick={() => setShowEmailEditor(true)}
              className="btn-primary flex items-center space-x-2"
            >
              <Mail size={18} />
              <span>Contact</span>
            </button>
          </div>
        }
      />

      {/* Company Overview */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
        {/* Main Info */}
        <div className="lg:col-span-2">
          <SectionCard title="Company Overview">
            <div className="space-y-4">
              <div className="flex items-center space-x-3 mb-4">
                <ScoreBadge score={company.score} size="lg" />
                <span className="text-sm text-gray-600">Engagement Score</span>
              </div>

              <p className="text-gray-700 leading-relaxed">{company.description}</p>

              <div className="grid grid-cols-2 gap-4 pt-4">
                <div className="flex items-center space-x-2 text-gray-600">
                  <Building2 size={18} />
                  <span className="text-sm">{company.industry}</span>
                </div>
                <div className="flex items-center space-x-2 text-gray-600">
                  <MapPin size={18} />
                  <span className="text-sm">{company.location}</span>
                </div>
                <div className="flex items-center space-x-2 text-gray-600">
                  <Users size={18} />
                  <span className="text-sm">{company.employees} employees</span>
                </div>
                <div className="flex items-center space-x-2 text-gray-600">
                  <DollarSign size={18} />
                  <span className="text-sm">{company.revenue} revenue</span>
                </div>
              </div>

              <div className="flex space-x-4 pt-4 border-t">
                <a
                  href={`https://${company.website}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center space-x-2 text-primary-600 hover:text-primary-700"
                >
                  <Globe size={18} />
                  <span className="text-sm">Website</span>
                </a>
                <a
                  href={`https://${company.linkedin}`}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center space-x-2 text-primary-600 hover:text-primary-700"
                >
                  <Linkedin size={18} />
                  <span className="text-sm">LinkedIn</span>
                </a>
              </div>
            </div>
          </SectionCard>

          {/* Recent Signals */}
          <div className="mt-6">
            <SectionCard title="Recent Signals & Activity">
              <div className="space-y-4">
                {signals.map((signal) => (
                  <SignalCard key={signal.id} signal={signal} />
                ))}
              </div>
            </SectionCard>
          </div>

          {/* Tech Stack */}
          <div className="mt-6">
            <SectionCard title="Technology Stack">
              <div className="flex flex-wrap gap-2">
                {['React', 'Node.js', 'PostgreSQL', 'AWS', 'Docker', 'Kubernetes', 'Redis', 'GraphQL'].map((tech) => (
                  <span
                    key={tech}
                    className="px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm"
                  >
                    {tech}
                  </span>
                ))}
              </div>
            </SectionCard>
          </div>
        </div>

        {/* Sidebar */}
        <div className="space-y-6">
          {/* Key Contacts */}
          <SectionCard title="Key Contacts">
            <div className="space-y-4">
              {contacts.map((contact, idx) => (
                <div key={idx} className="pb-4 border-b last:border-b-0 last:pb-0">
                  <h4 className="font-medium text-gray-900">{contact.name}</h4>
                  <p className="text-sm text-gray-600 mb-2">{contact.title}</p>
                  <div className="space-y-1">
                    <a
                      href={`mailto:${contact.email}`}
                      className="text-xs text-primary-600 hover:text-primary-700 flex items-center space-x-1"
                    >
                      <Mail size={14} />
                      <span>Email</span>
                    </a>
                    <a
                      href={`https://${contact.linkedin}`}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-xs text-primary-600 hover:text-primary-700 flex items-center space-x-1"
                    >
                      <Linkedin size={14} />
                      <span>LinkedIn</span>
                    </a>
                  </div>
                </div>
              ))}
            </div>
          </SectionCard>

          {/* Company Metrics */}
          <SectionCard title="Key Metrics">
            <div className="space-y-3">
              <div>
                <div className="flex items-center justify-between mb-1">
                  <span className="text-sm text-gray-600">Funding</span>
                  <span className="text-sm font-medium text-gray-900">$75M</span>
                </div>
                <div className="text-xs text-gray-500">Series B • 2024</div>
              </div>
              <div className="pt-3 border-t">
                <div className="flex items-center justify-between mb-1">
                  <span className="text-sm text-gray-600">Growth Rate</span>
                  <span className="text-sm font-medium text-green-600">↑ 45%</span>
                </div>
                <div className="text-xs text-gray-500">Year over year</div>
              </div>
              <div className="pt-3 border-t">
                <div className="flex items-center justify-between mb-1">
                  <span className="text-sm text-gray-600">Founded</span>
                  <span className="text-sm font-medium text-gray-900">{company.founded}</span>
                </div>
              </div>
            </div>
          </SectionCard>

          {/* Similar Companies */}
          <SectionCard title="Similar Companies">
            <div className="space-y-3">
              {['Fintech Corp', 'BankTech Solutions', 'PayFlow Systems'].map((name, idx) => (
                <div key={idx} className="flex items-center justify-between py-2">
                  <span className="text-sm text-gray-900">{name}</span>
                  <button className="text-primary-600 hover:text-primary-700 text-xs font-medium">
                    View
                  </button>
                </div>
              ))}
            </div>
          </SectionCard>
        </div>
      </div>

      {/* Email Editor Modal */}
      {showEmailEditor && (
        <EmailEditor
          prospect={{
            name: contacts[0].name,
            email: contacts[0].email,
            company: company.name,
            signal: 'raised $50M Series B',
          }}
          onClose={() => setShowEmailEditor(false)}
          onSend={handleSendEmail}
        />
      )}
    </div>
  );
};

export default ProspectProfile;
