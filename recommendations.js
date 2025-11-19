/**
 * Recommendations API functions
 */
import apiClient from './client'

export const recommendationsAPI = {
  getRecommendations: async (topN = 10) => {
    const response = await apiClient.get('/recommend/', { params: { top_n: topN } })
    return response.data
  },

  rateBook: async (bookId, rating) => {
    const response = await apiClient.post('/recommend/rate', {
      book_id: bookId,
      rating,
    })
    return response.data
  },

  getHistory: async () => {
    const response = await apiClient.get('/recommend/history')
    return response.data
  },

  explainRecommendation: async (bookId) => {
    const response = await apiClient.get(`/ai/explain-recommendation/${bookId}`)
    return response.data
  },
}


