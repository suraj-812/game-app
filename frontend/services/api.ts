import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

const API_BASE_URL = process.env.EXPO_PUBLIC_BACKEND_URL || 'http://localhost:8001';

const api = axios.create({
  baseURL: `${API_BASE_URL}/api`,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use(async (config) => {
  const token = await AsyncStorage.getItem('authToken');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auth APIs
export const authAPI = {
  register: (data: { username: string; email: string; password: string }) =>
    api.post('/auth/register', data),
  login: (data: { username: string; password: string }) =>
    api.post('/auth/login', data),
  getMe: () => api.get('/auth/me'),
  updateAvatar: (avatarId: string) =>
    api.patch('/auth/avatar', { avatarId }),
  refillEnergy: () => api.post('/auth/refill'),
};

// Quests APIs
export const questsAPI = {
  getQuests: () => api.get('/quests'),
  getQuest: (id: string) => api.get(`/quests/${id}`),
  submitAnswer: (id: string, data: { questionIndex: number; selectedOption: number }) =>
    api.post(`/quests/${id}/submit-answer`, data),
  restartQuest: (id: string) => api.post(`/quests/${id}/restart`),
};

// Battles APIs
export const battlesAPI = {
  getBattles: () => api.get('/battles'),
  createBattle: (data: { type?: string; category: string }) =>
    api.post('/battles/create', data),
  joinBattle: (inviteCode: string) =>
    api.post('/battles/join', { inviteCode }),
  getBattle: (id: string) => api.get(`/battles/${id}`),
};

// Friends APIs
export const friendsAPI = {
  getFriends: () => api.get('/friends'),
  sendRequest: (username: string) =>
    api.post('/friends/request', { username }),
  acceptRequest: (id: string) =>
    api.post(`/friends/accept/${id}`),
  rejectRequest: (id: string) =>
    api.post(`/friends/reject/${id}`),
};

// Leaderboard API
export const leaderboardAPI = {
  getLeaderboard: () => api.get('/leaderboard'),
};

export default api;