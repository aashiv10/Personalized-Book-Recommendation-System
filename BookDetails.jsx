/**
 * Book details page component with AI summary
 */
import { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import { booksAPI } from '../api/books'
import { aiAPI } from '../api/ai'
import { recommendationsAPI } from '../api/recommendations'

const BookDetails = () => {
  const { id } = useParams()
  const [book, setBook] = useState(null)
  const [summary, setSummary] = useState(null)
  const [loading, setLoading] = useState(true)
  const [summaryLoading, setSummaryLoading] = useState(false)
  const [rating, setRating] = useState(0)
  const [ratingSubmitted, setRatingSubmitted] = useState(false)

  useEffect(() => {
    loadBook()
  }, [id])

  const loadBook = async () => {
    try {
      const data = await booksAPI.getBook(id)
      setBook(data)
    } catch (error) {
      console.error('Failed to load book:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleGetSummary = async () => {
    if (!book) return
    setSummaryLoading(true)
    try {
      const data = await aiAPI.getSummary(book.title)
      setSummary(data)
    } catch (error) {
      console.error('Failed to get summary:', error)
    } finally {
      setSummaryLoading(false)
    }
  }

  const handleRate = async (value) => {
    setRating(value)
    try {
      await recommendationsAPI.rateBook(book.id, value)
      setRatingSubmitted(true)
      setTimeout(() => setRatingSubmitted(false), 3000)
    } catch (error) {
      console.error('Failed to rate book:', error)
    }
  }

  if (loading) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    )
  }

  if (!book) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-gray-500 text-lg">Book not found.</p>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="bg-white rounded-lg shadow-lg overflow-hidden">
          <div className="md:flex">
            <div className="md:w-1/3">
              {book.cover_image ? (
                <img
                  src={book.cover_image}
                  alt={book.title}
                  className="w-full h-full object-cover"
                />
              ) : (
                <div className="w-full h-96 bg-gradient-to-br from-primary-400 to-primary-600 flex items-center justify-center">
                  <span className="text-white text-6xl">📖</span>
                </div>
              )}
            </div>
            <div className="md:w-2/3 p-8">
              <h1 className="text-3xl font-bold text-gray-900 mb-2">{book.title}</h1>
              <p className="text-xl text-gray-600 mb-4">by {book.author}</p>
              <div className="flex items-center mb-4">
                <span className="bg-primary-100 text-primary-800 px-3 py-1 rounded-full text-sm font-medium">
                  {book.genre}
                </span>
                {book.rating > 0 && (
                  <div className="ml-4 flex items-center">
                    <span className="text-yellow-500">⭐</span>
                    <span className="ml-1 text-gray-700">{book.rating.toFixed(1)}</span>
                  </div>
                )}
              </div>
              <p className="text-gray-700 mb-6 leading-relaxed">{book.description}</p>

              {/* Rating Section */}
              <div className="mb-6">
                <p className="text-sm font-medium text-gray-700 mb-2">Rate this book:</p>
                <div className="flex space-x-2">
                  {[1, 2, 3, 4, 5].map((value) => (
                    <button
                      key={value}
                      onClick={() => handleRate(value)}
                      className={`text-2xl ${
                        rating >= value ? 'text-yellow-500' : 'text-gray-300'
                      } hover:text-yellow-500 transition-colors`}
                    >
                      ⭐
                    </button>
                  ))}
                </div>
                {ratingSubmitted && (
                  <p className="text-green-600 text-sm mt-2">Rating submitted!</p>
                )}
              </div>

              {/* AI Summary Button */}
              <button
                onClick={handleGetSummary}
                disabled={summaryLoading}
                className="bg-primary-600 hover:bg-primary-700 text-white px-6 py-3 rounded-lg font-semibold transition-colors disabled:opacity-50"
              >
                {summaryLoading ? 'Generating...' : 'Get AI Summary'}
              </button>
            </div>
          </div>

          {/* AI Summary Section */}
          {summary && (
            <div className="border-t border-gray-200 p-8 bg-gray-50">
              <h2 className="text-2xl font-bold text-gray-900 mb-4">AI-Generated Summary</h2>
              <div className="space-y-4">
                <div>
                  <h3 className="font-semibold text-gray-900 mb-2">Summary</h3>
                  <p className="text-gray-700 leading-relaxed">{summary.summary}</p>
                </div>
                <div>
                  <h3 className="font-semibold text-gray-900 mb-2">Why You Should Read It</h3>
                  <p className="text-gray-700 leading-relaxed">{summary.why_read}</p>
                </div>
                <div>
                  <h3 className="font-semibold text-gray-900 mb-2">Target Audience</h3>
                  <p className="text-gray-700 leading-relaxed">{summary.target_audience}</p>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <h3 className="font-semibold text-gray-900 mb-2">Genre</h3>
                    <p className="text-gray-700">{summary.genre}</p>
                  </div>
                  <div>
                    <h3 className="font-semibold text-gray-900 mb-2">Writing Style</h3>
                    <p className="text-gray-700">{summary.writing_style}</p>
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default BookDetails


