import React, { useState, useEffect } from 'react';
import { useUser } from '../context/UserContext';
import { getProducts, getUserInteractions, getDetailedRecommendations } from '../services/api';

const Dashboard = () => {
  const { currentUser, recordInteraction } = useUser();
  const [stats, setStats] = useState({
    totalProducts: 0,
    totalInteractions: 0,
    recommendations: []
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadDashboardData = async () => {
      if (!currentUser) return;

      try {
        const [productsResponse, interactionsResponse, recommendationsResponse] = await Promise.all([
          getProducts(),
          getUserInteractions(currentUser.id),
          getDetailedRecommendations(currentUser.id, 3)
        ]);

        setStats({
          totalProducts: productsResponse.data.total || 0,
          totalInteractions: interactionsResponse.data.length,
          recommendations: recommendationsResponse.data.recommendations || []
        });
      } catch (error) {
        console.error('Failed to load dashboard data:', error);
      } finally {
        setLoading(false);
      }
    };

    loadDashboardData();
  }, [currentUser]);

  const handleProductInteraction = async (productId, interactionType) => {
    await recordInteraction(productId, interactionType);
    // Refresh recommendations after interaction
    const recommendationsResponse = await getDetailedRecommendations(currentUser.id, 3);
    setStats(prev => ({
      ...prev,
      recommendations: recommendationsResponse.data.recommendations || []
    }));
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <p className="mt-2 text-gray-600">
          Welcome back! Here's your personalized overview.
        </p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="p-5">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-8 h-8 bg-indigo-500 rounded-md flex items-center justify-center">
                  <svg className="w-5 h-5 text-white" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M3 4a1 1 0 011-1h12a1 1 0 011 1v2a1 1 0 01-1 1H4a1 1 0 01-1-1V4zM3 10a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H4a1 1 0 01-1-1v-6zM14 9a1 1 0 00-1 1v6a1 1 0 001 1h2a1 1 0 001-1v-6a1 1 0 00-1-1h-2z" />
                  </svg>
                </div>
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Total Products
                  </dt>
                  <dd className="text-lg font-medium text-gray-900">
                    {stats.totalProducts}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>

        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="p-5">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-8 h-8 bg-green-500 rounded-md flex items-center justify-center">
                  <svg className="w-5 h-5 text-white" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                  </svg>
                </div>
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Your Interactions
                  </dt>
                  <dd className="text-lg font-medium text-gray-900">
                    {stats.totalInteractions}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>

        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="p-5">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <div className="w-8 h-8 bg-purple-500 rounded-md flex items-center justify-center">
                  <svg className="w-5 h-5 text-white" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                </div>
              </div>
              <div className="ml-5 w-0 flex-1">
                <dl>
                  <dt className="text-sm font-medium text-gray-500 truncate">
                    Recommendations
                  </dt>
                  <dd className="text-lg font-medium text-gray-900">
                    {stats.recommendations.length}
                  </dd>
                </dl>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Top Recommendations */}
      <div className="bg-white shadow rounded-lg">
        <div className="px-4 py-5 sm:p-6">
          <h3 className="text-lg leading-6 font-medium text-gray-900 mb-4">
            Recommended for You
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {stats.recommendations.map((rec) => (
              <div key={rec.product_id} className="border rounded-lg p-4 hover:shadow-md transition-shadow">
                <div className="aspect-w-16 aspect-h-9 mb-4">
                  <img
                    src={rec.product.image_url || 'https://via.placeholder.com/300x200'}
                    alt={rec.product.name}
                    className="w-full h-48 object-cover rounded-md"
                  />
                </div>
                <h4 className="font-semibold text-gray-900 mb-2">{rec.product.name}</h4>
                <p className="text-sm text-gray-600 mb-2">${rec.product.price}</p>
                <p className="text-sm text-gray-500 mb-3">{rec.product.category}</p>
                
                {rec.explanation && (
                  <div className="mb-3 p-3 bg-blue-50 rounded-md">
                    <p className="text-sm text-blue-800">{rec.explanation}</p>
                  </div>
                )}
                
                <div className="flex space-x-2">
                  <button
                    onClick={() => handleProductInteraction(rec.product_id, 'view')}
                    className="flex-1 bg-indigo-600 text-white px-3 py-2 rounded-md text-sm hover:bg-indigo-700"
                  >
                    View Details
                  </button>
                  <button
                    onClick={() => handleProductInteraction(rec.product_id, 'like')}
                    className="flex-1 bg-green-600 text-white px-3 py-2 rounded-md text-sm hover:bg-green-700"
                  >
                    Like
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
