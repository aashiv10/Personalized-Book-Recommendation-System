/**
 * Books API functions
 */
import apiClient from './client'

export const booksAPI = {
  getBooks: async (params = {}) => {
    const response = await apiClient.get('/books/', { params })
    return response.data
  },

  getBook: async (bookId) => {
    const response = await apiClient.get(`/books/${bookId}`)
    return response.data
  },

  createBook: async (bookData) => {
    const response = await apiClient.post('/books/', bookData)
    return response.data
  },

  updateBook: async (bookId, bookData) => {
    const response = await apiClient.put(`/books/${bookId}`, bookData)
    return response.data
  },

  deleteBook: async (bookId) => {
    await apiClient.delete(`/books/${bookId}`)
  },
}


