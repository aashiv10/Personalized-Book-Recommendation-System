# AI Book Recommendation & Summary App

A complete full-stack application for book recommendations powered by AI, featuring personalized recommendations, AI-generated summaries, and a modern React frontend.

## 🚀 Features

- **User Authentication**: JWT-based signup/login system
- **Book Database**: PostgreSQL database with 100+ sample books
- **Hybrid Recommendation Engine**: 
  - Content-based filtering using TF-IDF
  - Collaborative filtering using user ratings
  - Hybrid scoring system
- **AI-Powered Summaries**: OpenAI GPT-4 integration for book summaries
- **Recommendation Explanations**: AI explains why books are recommended
- **User Dashboard**: Track reading history and ratings
- **Admin Panel**: CRUD operations for managing books
- **Modern UI**: React + Vite + Tailwind CSS

## 📋 Tech Stack

### Backend
- **FastAPI**: Python web framework
- **PostgreSQL**: Database
- **SQLAlchemy**: ORM
- **JWT**: Authentication
- **OpenAI API**: AI summaries and explanations
- **scikit-learn**: Machine learning for recommendations

### Frontend
- **React 18**: UI library
- **Vite**: Build tool
- **Tailwind CSS**: Styling
- **React Router**: Navigation
- **Axios**: HTTP client

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 12+
- OpenAI API key

### Backend Setup

1. **Navigate to backend directory**:
```bash
cd backend
```

2. **Create virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**:
Create a `.env` file in the `backend` directory:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/book_recommendation_db
SECRET_KEY=your-secret-key-change-this-in-production
OPENAI_API_KEY=your-openai-api-key-here
OPENAI_MODEL=gpt-4o
```

5. **Create PostgreSQL database**:
```sql
CREATE DATABASE book_recommendation_db;
```

6. **Run database migrations** (tables are created automatically on first run)

7. **Seed the database**:
```bash
python seed_database.py
```

8. **Start the backend server**:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`
API documentation: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory**:
```bash
cd frontend
```

2. **Install dependencies**:
```bash
npm install
```

3. **Create environment file** (optional):
Create a `.env` file in the `frontend` directory:
```env
VITE_API_URL=http://localhost:8000
```

4. **Start the development server**:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## 📁 Project Structure

```
.
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── database.py          # Database configuration
│   │   ├── models.py            # SQLAlchemy models
│   │   ├── schemas.py           # Pydantic schemas
│   │   ├── seed_books.py        # Database seeder
│   │   ├── auth/
│   │   │   ├── routes.py        # Auth endpoints
│   │   │   ├── hashing.py       # Password hashing
│   │   │   └── jwt_handler.py   # JWT token handling
│   │   ├── books/
│   │   │   └── routes.py        # Book CRUD endpoints
│   │   ├── recommend/
│   │   │   ├── engine.py        # Recommendation engine
│   │   │   └── routes.py        # Recommendation endpoints
│   │   └── ai/
│   │       ├── openai_client.py # OpenAI integration
│   │       └── routes.py        # AI endpoints
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── api/                 # API client functions
│   │   ├── components/          # React components
│   │   ├── context/             # React context (Auth)
│   │   ├── pages/               # Page components
│   │   ├── App.jsx              # Main app component
│   │   └── main.jsx             # Entry point
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## 🔑 API Endpoints

### Authentication
- `POST /auth/signup` - Register new user
- `POST /auth/login` - Login user
- `POST /auth/refresh` - Refresh access token
- `GET /profile` - Get current user profile

### Books
- `GET /books/` - List all books (with filters)
- `GET /books/{id}` - Get book details
- `POST /books/` - Create book (admin only)
- `PUT /books/{id}` - Update book (admin only)
- `DELETE /books/{id}` - Delete book (admin only)

### Recommendations
- `GET /recommend/` - Get personalized recommendations
- `POST /recommend/rate` - Rate a book
- `GET /recommend/history` - Get user's rating history

### AI Features
- `POST /ai/summary` - Get AI-generated book summary
- `GET /ai/explain-recommendation/{book_id}` - Get explanation for recommendation

## 🎯 Usage

1. **Sign up** for a new account or **login** with existing credentials
2. **Browse books** and rate the ones you've read
3. **View recommendations** based on your preferences
4. **Get AI summaries** for any book
5. **Ask why** a book was recommended to you
6. **Track your reading** in the dashboard

### Admin Features

To create an admin user, you can either:
- Manually set `is_admin=True` in the database for a user
- Or modify the signup route to create the first user as admin

Admin users can:
- Create, update, and delete books
- Access the admin panel at `/admin`

## 🧪 Testing

### Backend
The FastAPI app includes automatic API documentation at `/docs` where you can test all endpoints.

### Frontend
The frontend includes error handling and loading states for all operations.

## 🚢 Deployment

### Backend
1. Set production environment variables
2. Use a production ASGI server like Gunicorn:
```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend
1. Build for production:
```bash
npm run build
```
2. Serve the `dist` folder with a web server (nginx, Apache, etc.)

## 📝 Notes

- Make sure to set a strong `SECRET_KEY` in production
- Keep your OpenAI API key secure
- The recommendation engine improves as users rate more books
- Database is seeded with 100+ sample books on first run

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

This project is open source and available under the MIT License.

