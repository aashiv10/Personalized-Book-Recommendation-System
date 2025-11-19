/**
 * Book card component for displaying book information
 */
import { Link } from 'react-router-dom'

const BookCard = ({ book, showRating = true }) => {
  return (
    <Link to={`/books/${book.id}`} className="block">
      <div className="bg-white rounded-lg shadow-md hover:shadow-xl transition-shadow duration-300 overflow-hidden">
        {book.cover_image ? (
          <img
            src={book.cover_image}
            alt={book.title}
            className="w-full h-64 object-cover"
          />
        ) : (
          <div className="w-full h-64 bg-gradient-to-br from-primary-400 to-primary-600 flex items-center justify-center">
            <span className="text-white text-4xl">📖</span>
          </div>
        )}
        <div className="p-4">
          <h3 className="text-lg font-semibold text-gray-900 mb-1 line-clamp-2">
            {book.title}
          </h3>
          <p className="text-sm text-gray-600 mb-2">by {book.author}</p>
          <p className="text-xs text-gray-500 mb-2">{book.genre}</p>
          {showRating && book.rating > 0 && (
            <div className="flex items-center">
              <span className="text-yellow-500">⭐</span>
              <span className="text-sm text-gray-700 ml-1">{book.rating.toFixed(1)}</span>
            </div>
          )}
        </div>
      </div>
    </Link>
  )
}

export default BookCard


