/**
 * AI API functions
 */
import apiClient from './client'

export const aiAPI = {
  getSummary: async (bookTitle) => {
    const response = await apiClient.post('/ai/summary', {
      book_title: bookTitle,
    })
    return response.data
  },
}


