# Development Guide

## Prerequisites

- Python 3.8+
- Node.js 16+
- OpenAI API key
- Git

## Local Development Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd ecommerce-recommender
```

### 2. Backend Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Set up environment variables
cp env.example .env
# Edit .env and add your OpenAI API key

# Initialize database with sample data
python app.py --init-db

# Start the backend server
python app.py
```

### 3. Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

### 4. Access the Application
- Backend API: http://localhost:5000
- Frontend: http://localhost:3000

## Project Structure

```
ecommerce-recommender/
├── app.py                 # Main Flask application
├── database.py            # Database configuration
├── requirements.txt       # Python dependencies
├── env.example           # Environment variables template
├── setup.bat             # Windows setup script
├── setup.sh              # Unix setup script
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
│   │   ├── context/
│   │   ├── services/
│   │   └── utils/
│   ├── public/
│   ├── package.json
│   └── tailwind.config.js
├── README.md
├── API_DOCUMENTATION.md
└── DEMO_SCRIPT.md
```

## Development Workflow

### Backend Development
1. Make changes to Flask app, models, or services
2. Test API endpoints using Postman or curl
3. Update database schema if needed
4. Run tests (when implemented)

### Frontend Development
1. Make changes to React components
2. Test UI changes in browser
3. Ensure API integration works
4. Update styling with Tailwind CSS

### Database Changes
1. Modify model files in `models/`
2. Update `utils/data_loader.py` if needed
3. Reinitialize database: `python app.py --init-db`

## Testing

### Manual Testing
- Test all API endpoints
- Verify recommendation accuracy
- Check LLM explanation quality
- Test frontend functionality

### Automated Testing (Future)
- Unit tests for recommendation engine
- API endpoint tests
- Frontend component tests
- Integration tests

## Environment Variables

```bash
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional
DATABASE_URL=sqlite:///recommender.db
FLASK_ENV=development
SECRET_KEY=your_secret_key_here
```

## Database Management

### Initialize Database
```bash
python app.py --init-db
```

### Reset Database
```bash
rm recommender.db
python app.py --init-db
```

### Database Schema
- **products**: Product information and features
- **users**: User profiles and preferences
- **interactions**: User-product interactions

## API Development

### Adding New Endpoints
1. Add route to `app.py`
2. Implement business logic in `services/`
3. Update API documentation
4. Test with frontend

### Recommendation Algorithm Updates
1. Modify `services/recommendation_engine.py`
2. Test with sample data
3. Update algorithm weights if needed
4. Document changes

## Frontend Development

### Adding New Components
1. Create component in `src/components/`
2. Add to appropriate page
3. Style with Tailwind CSS
4. Test responsiveness

### State Management
- Use React Context for global state
- Local state for component-specific data
- API calls through `services/api.js`

## Deployment

### Production Considerations
1. Use production database (PostgreSQL/MySQL)
2. Set up proper environment variables
3. Configure CORS for production domains
4. Implement authentication
5. Add rate limiting
6. Set up monitoring and logging

### Docker Deployment (Future)
```dockerfile
# Backend Dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]

# Frontend Dockerfile
FROM node:16-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
CMD ["npm", "start"]
```

## Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Check DATABASE_URL in .env
   - Ensure database file permissions

2. **OpenAI API Error**
   - Verify API key in .env
   - Check API quota and billing

3. **Frontend Build Error**
   - Clear node_modules and reinstall
   - Check Node.js version compatibility

4. **Recommendation Quality Issues**
   - Ensure sufficient sample data
   - Adjust algorithm weights
   - Check user interaction patterns

### Debug Mode
```bash
# Backend debug mode
export FLASK_ENV=development
python app.py

# Frontend debug mode
cd frontend
npm start
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Update documentation
6. Submit a pull request

## Performance Optimization

### Backend
- Database query optimization
- Caching recommendation results
- Async processing for LLM calls

### Frontend
- Component memoization
- Lazy loading
- Image optimization
- Bundle size optimization

## Security Considerations

1. **API Security**
   - Input validation
   - SQL injection prevention
   - Rate limiting
   - CORS configuration

2. **Data Privacy**
   - User data encryption
   - GDPR compliance
   - Data retention policies

3. **Authentication**
   - JWT tokens
   - Password hashing
   - Session management
