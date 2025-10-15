# E-commerce Product Recommender

A sophisticated product recommendation system that combines machine learning algorithms with LLM-powered explanations to help users discover products they'll love.

## Features

- **Smart Recommendations**: Uses collaborative filtering and content-based filtering
- **LLM Explanations**: AI-powered explanations for why products are recommended
- **User Behavior Tracking**: Analyzes user interactions to improve recommendations
- **Modern Dashboard**: Beautiful React frontend with real-time updates
- **RESTful API**: Clean backend API for easy integration

## Tech Stack

### Backend
- **Flask**: Python web framework
- **SQLAlchemy**: Database ORM
- **scikit-learn**: Machine learning algorithms
- **OpenAI API**: LLM-powered explanations
- **Pandas/NumPy**: Data processing

### Frontend
- **React**: Modern UI framework
- **Tailwind CSS**: Utility-first styling
- **Axios**: HTTP client
- **Recharts**: Data visualization

### Database
- **SQLite**: Development database (easily upgradeable to PostgreSQL/MySQL)

## Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- OpenAI API key

### Backend Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

3. **Initialize database**:
   ```bash
   python app.py --init-db
   ```

4. **Run the server**:
   ```bash
   python app.py
   ```

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start development server**:
   ```bash
   npm start
   ```

4. **Open browser**: Navigate to `http://localhost:3000`

## API Endpoints

### Recommendations
- `GET /api/recommendations/{user_id}` - Get personalized recommendations
- `POST /api/recommendations/explain` - Get LLM explanation for recommendation

### Products
- `GET /api/products` - List all products
- `GET /api/products/{product_id}` - Get product details
- `POST /api/products` - Create new product

### User Interactions
- `POST /api/interactions` - Record user interaction (view, like, purchase)
- `GET /api/interactions/{user_id}` - Get user interaction history

## Project Structure

```
ecommerce-recommender/
├── app.py                 # Main Flask application
├── models/               # Database models
│   ├── __init__.py
│   ├── product.py
│   ├── user.py
│   └── interaction.py
├── services/             # Business logic
│   ├── __init__.py
│   ├── recommendation_engine.py
│   └── llm_service.py
├── utils/               # Utility functions
│   ├── __init__.py
│   └── data_loader.py
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── utils/
│   └── public/
├── data/               # Sample data
│   ├── products.csv
│   └── interactions.csv
└── requirements.txt
```

## Recommendation Algorithm

The system uses a hybrid approach combining:

1. **Collaborative Filtering**: Finds users with similar preferences
2. **Content-Based Filtering**: Recommends products similar to user's liked items
3. **Popularity-Based**: Includes trending products
4. **LLM Explanation**: Generates natural language explanations

## Sample Data

The system comes with sample data including:
- 100+ diverse products across multiple categories
- Simulated user interactions (views, likes, purchases)
- Product features and descriptions

## Configuration

### Environment Variables
- `OPENAI_API_KEY`: Your OpenAI API key for LLM explanations
- `DATABASE_URL`: Database connection string
- `FLASK_ENV`: Environment (development/production)

### Recommendation Settings
- Number of recommendations per user
- Explanation length and style
- Algorithm weights and parameters

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Demo

Check out the demo video showcasing:
- User registration and profile setup
- Product browsing and interaction tracking
- Personalized recommendation generation
- LLM-powered explanation display
- Dashboard analytics and insights

## Support

For questions or issues, please open a GitHub issue or contact the development team.
