/**
 * Recommendations page component
 */
import { useState, useEffect } from 'react'
import { recommendationsAPI } from '../api/recommendations'
import { aiAPI } from '../api/ai'
import BookCard from '../components/BookCard'

const Recommendations = () => {
  const [recommendations, setRecommendations] = useState([])
  const [loading, setLoading] = useState(true)
  const [explanations, setExplanations] = useState({})

  useEffect(() => {
    loadRecommendations()
  }, [])

  const loadRecommendations = async () => {
    setLoading(true)
    try {
      const data = await recommendationsAPI.getRecommendations(10)
      setRecommendations(data)
    } catch (error) {
      console.error('Failed to load recommendations:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleExplain = async (bookId) => {
    if (explanations[bookId]) return
    
    try {
      const data = await recommendationsAPI.explainRecommendation(bookId)
      setExplanations(prev => ({ ...prev, [bookId]: data.explanation }))
    } catch (error) {
      console.error('Failed to get explanation:', error)
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">Your Recommendations</h1>
        <p className="text-gray-600 mb-8">
          Personalized book recommendations based on your reading preferences and ratings.
        </p>

        {loading ? (
          <div className="flex justify-center items-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
          </div>
        ) : recommendations.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-gray-500 text-lg mb-4">
              No recommendations yet. Start rating books to get personalized recommendations!
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
            {recommendations.map((rec) => (
              <div key={rec.book.id} className="bg-white rounded-lg shadow-md overflow-hidden">
                <BookCard book={rec.book} />
                <div className="p-4">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-sm text-gray-600">
                      Match: {(rec.score * 100).toFixed(0)}%
                    </span>
                  </div>
                  <button
                    onClick={() => handleExplain(rec.book.id)}
                    className="text-sm text-primary-600 hover:text-primary-700 font-medium"
                  >
                    {explanations[rec.book.id] ? '✓ Explained' : 'Why recommended?'}
                  </button>
                  {explanations[rec.book.id] && (
                    <p className="mt-2 text-xs text-gray-600 italic">
                      {explanations[rec.book.id]}
                    </p>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default Recommendations


