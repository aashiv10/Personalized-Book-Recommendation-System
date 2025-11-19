/**
 * Landing page component
 */
import { Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

const Landing = () => {
  const { isAuthenticated } = useAuth()

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 to-primary-100">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
        <div className="text-center">
          <h1 className="text-5xl font-bold text-gray-900 mb-4">
            Discover Your Next Favorite Book
          </h1>
          <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
            AI-powered book recommendations tailored to your reading preferences.
            Get personalized suggestions and explore summaries powered by advanced AI.
          </p>
          {!isAuthenticated ? (
            <div className="flex justify-center space-x-4">
              <Link
                to="/signup"
                className="bg-primary-600 hover:bg-primary-700 text-white px-8 py-3 rounded-lg text-lg font-semibold transition-colors"
              >
                Get Started
              </Link>
              <Link
                to="/login"
                className="bg-white hover:bg-gray-50 text-primary-600 px-8 py-3 rounded-lg text-lg font-semibold border-2 border-primary-600 transition-colors"
              >
                Login
              </Link>
            </div>
          ) : (
            <div className="flex justify-center space-x-4">
              <Link
                to="/recommendations"
                className="bg-primary-600 hover:bg-primary-700 text-white px-8 py-3 rounded-lg text-lg font-semibold transition-colors"
              >
                View Recommendations
              </Link>
              <Link
                to="/books"
                className="bg-white hover:bg-gray-50 text-primary-600 px-8 py-3 rounded-lg text-lg font-semibold border-2 border-primary-600 transition-colors"
              >
                Browse Books
              </Link>
            </div>
          )}
        </div>

        <div className="mt-20 grid md:grid-cols-3 gap-8">
          <div className="bg-white p-6 rounded-lg shadow-md">
            <div className="text-4xl mb-4">🤖</div>
            <h3 className="text-xl font-semibold mb-2">AI-Powered Recommendations</h3>
            <p className="text-gray-600">
              Get personalized book recommendations using advanced machine learning algorithms
              that understand your reading preferences.
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-md">
            <div className="text-4xl mb-4">📝</div>
            <h3 className="text-xl font-semibold mb-2">AI Book Summaries</h3>
            <p className="text-gray-600">
              Get detailed AI-generated summaries, insights, and recommendations
              for any book in our collection.
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-md">
            <div className="text-4xl mb-4">⭐</div>
            <h3 className="text-xl font-semibold mb-2">Rate & Track</h3>
            <p className="text-gray-600">
              Rate books you've read, track your reading history, and build
              your personalized reading profile.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Landing


