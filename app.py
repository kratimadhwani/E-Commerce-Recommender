from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os
import argparse
from datetime import datetime

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///recommender.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
from database import db
db.init_app(app)
CORS(app)

# Import models
from models.product import Product
from models.user import User
from models.interaction import Interaction

# Import services
from services.recommendation_engine import RecommendationEngine
from services.llm_service import LLMService

# Initialize services
recommendation_engine = RecommendationEngine()
llm_service = LLMService()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products with optional filtering"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    category = request.args.get('category')
    
    query = Product.query
    
    if category:
        query = query.filter(Product.category == category)
    
    products = query.paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return jsonify({
        'products': [product.to_dict() for product in products.items],
        'total': products.total,
        'pages': products.pages,
        'current_page': page
    })

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Get specific product details"""
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict())

@app.route('/api/products', methods=['POST'])
def create_product():
    """Create a new product"""
    data = request.get_json()
    
    product = Product(
        name=data['name'],
        description=data['description'],
        price=data['price'],
        category=data['category'],
        brand=data.get('brand', ''),
        image_url=data.get('image_url', ''),
        features=data.get('features', {})
    )
    
    db.session.add(product)
    db.session.commit()
    
    return jsonify(product.to_dict()), 201

@app.route('/api/users', methods=['POST'])
def create_user():
    """Create a new user"""
    data = request.get_json()
    
    user = User(
        name=data['name'],
        email=data['email'],
        preferences=data.get('preferences', {})
    )
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify(user.to_dict()), 201

@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user details"""
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())

@app.route('/api/interactions', methods=['POST'])
def record_interaction():
    """Record user interaction with product"""
    data = request.get_json()
    
    interaction = Interaction(
        user_id=data['user_id'],
        product_id=data['product_id'],
        interaction_type=data['interaction_type'],  # 'view', 'like', 'purchase'
        rating=data.get('rating'),
        timestamp=datetime.now()
    )
    
    db.session.add(interaction)
    db.session.commit()
    
    return jsonify({'message': 'Interaction recorded successfully'}), 201

@app.route('/api/interactions/<int:user_id>', methods=['GET'])
def get_user_interactions(user_id):
    """Get user interaction history"""
    interactions = Interaction.query.filter_by(user_id=user_id).all()
    return jsonify([interaction.to_dict() for interaction in interactions])

@app.route('/api/recommendations/<int:user_id>', methods=['GET'])
def get_recommendations(user_id):
    """Get personalized product recommendations for user"""
    limit = request.args.get('limit', 10, type=int)
    
    try:
        recommendations = recommendation_engine.get_recommendations(user_id, limit)
        return jsonify({
            'user_id': user_id,
            'recommendations': recommendations,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommendations/explain', methods=['POST'])
def explain_recommendation():
    """Get LLM explanation for why a product is recommended"""
    data = request.get_json()
    
    try:
        explanation = llm_service.explain_recommendation(
            user_id=data['user_id'],
            product_id=data['product_id'],
            recommendation_reason=data.get('reason', '')
        )
        
        return jsonify({
            'explanation': explanation,
            'user_id': data['user_id'],
            'product_id': data['product_id']
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/recommendations/<int:user_id>/detailed', methods=['GET'])
def get_detailed_recommendations(user_id):
    """Get recommendations with explanations"""
    limit = request.args.get('limit', 5, type=int)
    
    try:
        recommendations = recommendation_engine.get_recommendations(user_id, limit)
        detailed_recommendations = []
        
        for rec in recommendations:
            explanation = llm_service.explain_recommendation(
                user_id=user_id,
                product_id=rec['product_id'],
                recommendation_reason=rec.get('reason', '')
            )
            
            detailed_recommendations.append({
                **rec,
                'explanation': explanation
            })
        
        return jsonify({
            'user_id': user_id,
            'recommendations': detailed_recommendations,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def init_db():
    """Initialize database with sample data"""
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        
        print("Loading sample data...")
        from utils.data_loader import load_sample_data
        load_sample_data()
        
        print("Database initialized successfully!")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='E-commerce Product Recommender API')
    parser.add_argument('--init-db', action='store_true', help='Initialize database with sample data')
    parser.add_argument('--port', type=int, default=5000, help='Port to run the server on')
    parser.add_argument('--host', default='0.0.0.0', help='Host to run the server on')
    
    args = parser.parse_args()
    
    if args.init_db:
        init_db()
    else:
        app.run(host=args.host, port=args.port, debug=True)
