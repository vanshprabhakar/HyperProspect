import axios from 'axios';

// Create axios instance with default config
const api = axios.create({
  baseURL: process.env.VITE_API_URL || 'http://localhost:8000/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for adding auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for handling errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response) {
      // Server responded with error
      const { status, data } = error.response;

      if (status === 401) {
        // Unauthorized - clear token and redirect to login
        localStorage.removeItem('authToken');
        window.location.href = '/login';
      }

      return Promise.reject({
        status,
        message: data.message || 'An error occurred',
        data,
      });
    } else if (error.request) {
      // Request made but no response
      return Promise.reject({
        message: 'Network error. Please check your connection.',
      });
    } else {
      // Something else happened
      return Promise.reject({
        message: error.message || 'An unexpected error occurred',
      });
    }
  }
);

// API methods
export const prospectAPI = {
  search: (params) => api.get('/prospects/search', { params }),
  getById: (id) => api.get(`/prospects/${id}`),
  save: (id) => api.post(`/prospects/${id}/save`),
};

export const signalsAPI = {
  getAll: (params) => api.get('/signals', { params }),
  getByCompany: (companyId) => api.get(`/signals/company/${companyId}`),
};

export const clientsAPI = {
  getAll: (params) => api.get('/clients', { params }),
  getById: (id) => api.get(`/clients/${id}`),
  updateHealth: (id, data) => api.put(`/clients/${id}/health`, data),
};

export const emailAPI = {
  send: (data) => api.post('/emails/send', data),
  generateAI: (prospectId) => api.post(`/emails/generate/${prospectId}`),
};

export const dashboardAPI = {
  getStats: () => api.get('/dashboard/stats'),
  getRecentActivity: () => api.get('/dashboard/activity'),
};

export default api;
