import React, { useState, useEffect } from 'react';
import { useUser } from '../context/UserContext';
import { getDetailedRecommendations, explainRecommendation } from '../services/api';

const Recommendations = () => {
  const { currentUser, recordInteraction } = useUser();
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [lastUpdated, setLastUpdated] = useState(null);
  const [explanationLoading, setExplanationLoading] = useState({});

  useEffect(() => {
    if (currentUser) {
      loadRecommendations();
    }
  }, [currentUser]);

  const loadRecommendations = async (isRefresh = false) => {
    if (isRefresh) {
      setRefreshing(true);
    } else {
      setLoading(true);
    }
    
    try {
      const response = await getDetailedRecommendations(currentUser.id, 10);
      setRecommendations(response.data.recommendations || []);
      setLastUpdated(new Date().toLocaleTimeString());
    } catch (error) {
      console.error('Failed to load recommendations:', error);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  };

  const handleProductInteraction = async (productId, interactionType) => {
    await recordInteraction(productId, interactionType);
  };

  const generateExplanation = async (productId, reason) => {
    setExplanationLoading(prev => ({ ...prev, [productId]: true }));
    
    try {
      const response = await explainRecommendation({
        user_id: currentUser.id,
        product_id: productId,
        reason: reason
      });
      
      // Update the recommendation with the new explanation
      setRecommendations(prev => 
        prev.map(rec => 
          rec.product_id === productId 
            ? { ...rec, explanation: response.data.explanation }
            : rec
        )
      );
    } catch (error) {
      console.error('Failed to generate explanation:', error);
    } finally {
      setExplanationLoading(prev => ({ ...prev, [productId]: false }));
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Your Recommendations</h1>
        <p className="mt-2 text-gray-600">
          Personalized product recommendations based on your preferences and behavior.
        </p>
      </div>

      {recommendations.length === 0 ? (
        <div className="text-center py-12">
          <div className="mx-auto h-12 w-12 text-gray-400">
            <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z" />
            </svg>
          </div>
          <h3 className="mt-2 text-sm font-medium text-gray-900">No recommendations yet</h3>
          <p className="mt-1 text-sm text-gray-500">
            Start browsing products to get personalized recommendations.
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {recommendations.map((rec, index) => (
            <div key={rec.product_id} className="bg-white rounded-lg shadow-md overflow-hidden">
              <div className="flex">
                <div className="flex-shrink-0 w-48 h-48">
                  <img
                    src={rec.product.image_url || 'https://via.placeholder.com/300x200'}
                    alt={rec.product.name}
                    className="w-full h-full object-cover"
                  />
                </div>
                
                <div className="flex-1 p-6">
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <h3 className="text-lg font-semibold text-gray-900 mb-2">
                        #{index + 1} {rec.product.name}
                      </h3>
                      <p className="text-sm text-gray-600 mb-3 line-clamp-2">
                        {rec.product.description}
                      </p>
                      
                      <div className="flex items-center space-x-4 mb-3">
                        <span className="text-xl font-bold text-indigo-600">
                          ${rec.product.price}
                        </span>
                        <span className="text-sm text-gray-500 bg-gray-100 px-2 py-1 rounded">
                          {rec.product.category}
                        </span>
                        <span className="text-sm text-gray-500">
                          Score: {rec.score.toFixed(2)}
                        </span>
                      </div>
                      
                      {rec.methods && (
                        <div className="mb-3">
                          <span className="text-xs text-gray-500">Based on: </span>
                          <span className="text-xs text-indigo-600">
                            {rec.methods.join(', ')}
                          </span>
                        </div>
                      )}
                    </div>
                  </div>
                  
                  {/* Explanation Section */}
                  <div className="mb-4">
                    {rec.explanation ? (
                      <div className="p-3 bg-blue-50 rounded-md">
                        <p className="text-sm text-blue-800">{rec.explanation}</p>
                      </div>
                    ) : (
                      <button
                        onClick={() => generateExplanation(rec.product_id, rec.reason)}
                        disabled={explanationLoading[rec.product_id]}
                        className="text-sm text-indigo-600 hover:text-indigo-800 disabled:opacity-50"
                      >
                        {explanationLoading[rec.product_id] ? 'Generating...' : 'Why is this recommended?'}
                      </button>
                    )}
                  </div>
                  
                  {/* Action Buttons */}
                  <div className="flex space-x-3">
                    <button
                      onClick={() => handleProductInteraction(rec.product_id, 'view')}
                      className="flex-1 bg-indigo-600 text-white px-4 py-2 rounded-md text-sm hover:bg-indigo-700 transition-colors"
                    >
                      View Details
                    </button>
                    <button
                      onClick={() => handleProductInteraction(rec.product_id, 'like')}
                      className="flex-1 bg-green-600 text-white px-4 py-2 rounded-md text-sm hover:bg-green-700 transition-colors"
                    >
                      Like
                    </button>
                    <button
                      onClick={() => handleProductInteraction(rec.product_id, 'purchase')}
                      className="flex-1 bg-purple-600 text-white px-4 py-2 rounded-md text-sm hover:bg-purple-700 transition-colors"
                    >
                      Purchase
                    </button>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
      
      {/* Refresh Button */}
      <div className="text-center">
        <button
          onClick={() => loadRecommendations(true)}
          disabled={refreshing}
          className="bg-indigo-600 text-white px-6 py-2 rounded-md hover:bg-indigo-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {refreshing ? 'Refreshing...' : 'Refresh Recommendations'}
        </button>
        {lastUpdated && (
          <p className="text-sm text-gray-500 mt-2">
            Last updated: {lastUpdated}
          </p>
        )}
      </div>
    </div>
  );
};

export default Recommendations;
