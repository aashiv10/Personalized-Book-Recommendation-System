/**
 * Authentication API functions
 */
import apiClient from './client'

export const authAPI = {
  signup: async (email, username, password) => {
    const response = await apiClient.post('/auth/signup', {
      email,
      username,
      password,
    })
    return response.data
  },

  login: async (email, password) => {
    const response = await apiClient.post('/auth/login', {
      email,
      password,
    })
    const { access_token, refresh_token } = response.data
    localStorage.setItem('access_token', access_token)
    localStorage.setItem('refresh_token', refresh_token)
    return response.data
  },

  logout: () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  },

  getProfile: async () => {
    const response = await apiClient.get('/profile')
    return response.data
  },
}


