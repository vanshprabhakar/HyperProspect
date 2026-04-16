/**
 * Analysis Service
 * Calls real backend API for company analysis
 */

import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5001';
const API_KEY = import.meta.env.VITE_API_KEY || 'dev-key-123';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000, // 30 seconds for analysis
  headers: {
    'Content-Type': 'application/json',
    'X-API-Key': API_KEY
  }
});

/**
 * Analyze a company
 * @param {string} companyName - Company name
 * @param {string} website - Company website URL
 * @returns {Promise<Object>} Analysis result
 */
export const analyzeCompany = async (companyName, website) => {
  try {
    const response = await api.post('/api/analyze', {
      company_name: companyName,
      website: website
    });

    return {
      success: response.data.status !== 'error',
      status: response.data.status,
      data: response.data.data,
      errors: response.data.data?.errors || [],
      meta: response.data.meta
    };
  } catch (error) {
    console.error('Analysis API error:', error);

    if (error.response) {
      return {
        success: false,
        status: 'error',
        error: error.response.data.error || 'API error',
        data: null
      };
    } else if (error.request) {
      return {
        success: false,
        status: 'error',
        error: 'Network error - could not reach server',
        data: null
      };
    } else {
      return {
        success: false,
        status: 'error',
        error: error.message,
        data: null
      };
    }
  }
};

/**
 * Health check
 */
export const checkHealth = async () => {
  try {
    const response = await api.get('/api/health');
    return response.data;
  } catch (error) {
    return {
      status: 'unhealthy',
      error: error.message
    };
  }
};

export default {
  analyzeCompany,
  checkHealth
};
