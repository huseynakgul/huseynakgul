import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

// NOTE: Replace with your actual backend URL.
// For local development with an Android emulator, this is typically 10.0.2.2.
// For a physical device, it's your computer's network IP address.
const API_URL = 'http://10.0.2.2:5000/api';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor to add the auth token to every request if it exists
api.interceptors.request.use(
  async (config) => {
    const token = await AsyncStorage.getItem('userToken');
    if (token) {
      config.headers['x-auth-token'] = token;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

export default api;
