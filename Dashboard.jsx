/**
 * User dashboard page component
 */
import { useState, useEffect } from 'react'
import { recommendationsAPI } from '../api/recommendations'
import { booksAPI } from '../api/books'
import { Link } from 'react-router-dom'
import BookCard from '../components/BookCard'

const Dashboard = () => {
  const [history, setHistory] = useState(null)
  const [recentBooks, setRecentBooks] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadDashboard()
  }, [])

  const loadDashboard = async () => {
    setLoading(true)
    try {
      const [historyData, recommendationsData] = await Promise.all([
        recommendationsAPI.getHistory(),
        recommendationsAPI.getRecommendations(5),
      ])
      setHistory(historyData)
      
      // Get book details for rated books
      if (historyData.ratings && historyData.ratings.length > 0) {
        const bookPromises = historyData.ratings
          .slice(0, 6)
          .map((rating) => booksAPI.getBook(rating.book_id))
        const books = await Promise.all(bookPromises)
        setRecentBooks(books)
      }
    } catch (error) {
      console.error('Failed to load dashboard:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Your Dashboard</h1>

        <div className="grid md:grid-cols-3 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-xl font-semibold text-gray-900 mb-2">Books Rated</h2>
            <p className="text-3xl font-bold text-primary-600">{history?.total_rated || 0}</p>
          </div>
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-xl font-semibold text-gray-900 mb-2">Average Rating</h2>
            <p className="text-3xl font-bold text-primary-600">
              {history?.ratings?.length > 0
                ? (
                    history.ratings.reduce((sum, r) => sum + r.rating, 0) /
                    history.ratings.length
                  ).toFixed(1)
                : '0.0'}
            </p>
          </div>
          <div className="bg-white rounded-lg shadow-md p-6">
            <Link
              to="/recommendations"
              className="block text-xl font-semibold text-gray-900 mb-2 hover:text-primary-600"
            >
              View Recommendations
            </Link>
            <p className="text-gray-600">Get personalized book suggestions</p>
          </div>
        </div>

        {recentBooks.length > 0 && (
          <div className="mb-8">
            <h2 className="text-2xl font-bold text-gray-900 mb-4">Your Rated Books</h2>
            <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
              {recentBooks.map((book) => {
                const rating = history.ratings.find((r) => r.book_id === book.id)
                return (
                  <div key={book.id}>
                    <BookCard book={book} />
                    {rating && (
                      <div className="mt-2 text-center">
                        <span className="text-sm text-gray-600">
                          Your rating: {rating.rating} ⭐
                        </span>
                      </div>
                    )}
                  </div>
                )
              })}
            </div>
          </div>
        )}

        {history?.ratings && history.ratings.length === 0 && (
          <div className="bg-white rounded-lg shadow-md p-8 text-center">
            <p className="text-gray-600 text-lg mb-4">
              You haven't rated any books yet.
            </p>
            <Link
              to="/books"
              className="inline-block bg-primary-600 hover:bg-primary-700 text-white px-6 py-3 rounded-lg font-semibold transition-colors"
            >
              Browse Books
            </Link>
          </div>
        )}
      </div>
    </div>
  )
}

export default Dashboard


