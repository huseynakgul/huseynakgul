import React, { createContext, useState, useEffect } from 'react';
import AsyncStorage from '@react-native-async-storage/async-storage';
import api from '../services/api';

// Create the context
export const AuthContext = createContext();

// Create the provider component
export const AuthProvider = ({ children }) => {
  const [userToken, setUserToken] = useState(null);
  const [isLoading, setIsLoading] = useState(true);

  // Check for token on initial load
  useEffect(() => {
    const bootstrapAsync = async () => {
      let token;
      try {
        token = await AsyncStorage.getItem('userToken');
      } catch (e) {
        console.error('Restoring token failed', e);
      }
      setUserToken(token);
      setIsLoading(false);
    };

    bootstrapAsync();
  }, []);

  const authContext = {
    userToken,
    isLoading,
    login: async (email, password) => {
      try {
        const response = await api.post('/auth/login', { email, password });
        const { token } = response.data;
        setUserToken(token);
        await AsyncStorage.setItem('userToken', token);
      } catch (error) {
        // Propagate the error to be caught in the component
        throw error;
      }
    },
    register: async (userData) => {
        try {
          const response = await api.post('/auth/register', userData);
          const { token } = response.data;
          setUserToken(token);
          await AsyncStorage.setItem('userToken', token);
        } catch (error) {
          throw error;
        }
      },
    logout: async () => {
      setUserToken(null);
      await AsyncStorage.removeItem('userToken');
    },
  };

  return (
    <AuthContext.Provider value={authContext}>
      {children}
    </AuthContext.Provider>
  );
};
