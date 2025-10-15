import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Products API
export const getProducts = (params = {}) => api.get('/products', { params });
export const getProduct = (id) => api.get(`/products/${id}`);
export const createProduct = (data) => api.post('/products', data);

// Users API
export const getUsers = () => api.get('/users');
export const getUser = (id) => api.get(`/users/${id}`);
export const createUser = (data) => api.post('/users', data);

// Interactions API
export const recordInteraction = (data) => api.post('/interactions', data);
export const getUserInteractions = (userId) => api.get(`/interactions/${userId}`);

// Recommendations API
export const getRecommendations = (userId, limit = 10) => 
  api.get(`/recommendations/${userId}`, { params: { limit } });

export const getDetailedRecommendations = (userId, limit = 5) => 
  api.get(`/recommendations/${userId}/detailed`, { params: { limit } });

export const explainRecommendation = (data) => 
  api.post('/recommendations/explain', data);

// Health check
export const healthCheck = () => api.get('/health');

export default api;
