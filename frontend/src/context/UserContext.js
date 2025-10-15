import React, { createContext, useContext, useState, useEffect } from 'react';
import { getUser, recordInteraction as apiRecordInteraction } from '../services/api';

const UserContext = createContext();

export const useUser = () => {
  const context = useContext(UserContext);
  if (!context) {
    throw new Error('useUser must be used within a UserProvider');
  }
  return context;
};

export const UserProvider = ({ children }) => {
  const [currentUser, setCurrentUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Initialize with a default user for demo purposes
    const initializeUser = async () => {
      try {
        // For demo, we'll use user ID 1
        const response = await getUser(1);
        setCurrentUser(response.data);
      } catch (error) {
        console.error('Failed to load user:', error);
        // Create a demo user if none exists
        const demoUser = {
          id: 1,
          name: 'Demo User',
          email: 'demo@example.com',
          preferences: {}
        };
        setCurrentUser(demoUser);
      } finally {
        setLoading(false);
      }
    };

    initializeUser();
  }, []);

  const recordInteraction = async (productId, interactionType, rating = null) => {
    if (!currentUser) return;

    try {
      await apiRecordInteraction({
        user_id: currentUser.id,
        product_id: productId,
        interaction_type: interactionType,
        rating: rating
      });
    } catch (error) {
      console.error('Failed to record interaction:', error);
    }
  };

  const value = {
    currentUser,
    setCurrentUser,
    loading,
    recordInteraction
  };

  return (
    <UserContext.Provider value={value}>
      {children}
    </UserContext.Provider>
  );
};
