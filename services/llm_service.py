import openai
import os
from models.product import Product
from models.user import User
from models.interaction import Interaction

class LLMService:
    """Service for generating LLM-powered explanations"""
    
    def __init__(self):
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key and api_key != 'your_openai_api_key_here':
            self.client = openai.OpenAI(api_key=api_key)
        else:
            self.client = None
    
    def explain_recommendation(self, user_id, product_id, recommendation_reason=""):
        """Generate explanation for why a product is recommended to a user"""
        try:
            # Get user and product information
            user = User.query.get(user_id)
            product = Product.query.get(product_id)
            
            if not user or not product:
                return "Unable to generate explanation: User or product not found."
            
            # Get user's interaction history
            user_interactions = Interaction.query.filter_by(user_id=user_id).all()
            user_preferences = self._analyze_user_preferences(user_interactions)
            
            # Create context for the LLM
            context = self._build_context(user, product, user_preferences, recommendation_reason)
            
            # Generate explanation using OpenAI
            if self.client:
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful e-commerce assistant that explains product recommendations in a friendly, personalized way. Keep explanations concise (2-3 sentences) and focus on why this product matches the user's preferences."
                        },
                        {
                            "role": "user",
                            "content": context
                        }
                    ],
                    max_tokens=150,
                    temperature=0.7
                )
                
                return response.choices[0].message.content.strip()
            else:
                # Fallback when no OpenAI API key is provided
                return self._generate_fallback_explanation(user_id, product_id, recommendation_reason)
            
        except Exception as e:
            # Fallback explanation if LLM fails
            return self._generate_fallback_explanation(user_id, product_id, recommendation_reason)
    
    def _analyze_user_preferences(self, interactions):
        """Analyze user's preferences based on interaction history"""
        preferences = {
            'categories': {},
            'brands': {},
            'price_range': {'min': float('inf'), 'max': 0},
            'interaction_types': {}
        }
        
        for interaction in interactions:
            product = Product.query.get(interaction.product_id)
            if not product:
                continue
            
            # Track categories
            category = product.category
            if category not in preferences['categories']:
                preferences['categories'][category] = 0
            preferences['categories'][category] += 1
            
            # Track brands
            if product.brand:
                brand = product.brand
                if brand not in preferences['brands']:
                    preferences['brands'][brand] = 0
                preferences['brands'][brand] += 1
            
            # Track price range
            price = product.price
            preferences['price_range']['min'] = min(preferences['price_range']['min'], price)
            preferences['price_range']['max'] = max(preferences['price_range']['max'], price)
            
            # Track interaction types
            interaction_type = interaction.interaction_type
            if interaction_type not in preferences['interaction_types']:
                preferences['interaction_types'][interaction_type] = 0
            preferences['interaction_types'][interaction_type] += 1
        
        return preferences
    
    def _build_context(self, user, product, user_preferences, recommendation_reason):
        """Build context for LLM explanation"""
        context_parts = [
            f"User: {user.name}",
            f"Product: {product.name} - {product.description}",
            f"Product Category: {product.category}",
            f"Product Price: ${product.price}",
        ]
        
        if product.brand:
            context_parts.append(f"Product Brand: {product.brand}")
        
        # Add user preferences
        if user_preferences['categories']:
            top_categories = sorted(user_preferences['categories'].items(), key=lambda x: x[1], reverse=True)[:3]
            context_parts.append(f"User's favorite categories: {', '.join([cat for cat, _ in top_categories])}")
        
        if user_preferences['brands']:
            top_brands = sorted(user_preferences['brands'].items(), key=lambda x: x[1], reverse=True)[:3]
            context_parts.append(f"User's favorite brands: {', '.join([brand for brand, _ in top_brands])}")
        
        if user_preferences['price_range']['min'] != float('inf'):
            context_parts.append(f"User's price range: ${user_preferences['price_range']['min']:.2f} - ${user_preferences['price_range']['max']:.2f}")
        
        # Add recommendation reason
        if recommendation_reason:
            context_parts.append(f"Recommendation reason: {recommendation_reason}")
        
        return "\n".join(context_parts)
    
    def _generate_fallback_explanation(self, user_id, product_id, recommendation_reason):
        """Generate a fallback explanation when LLM fails"""
        product = Product.query.get(product_id)
        if not product:
            return "This product is recommended based on your preferences and similar users' choices."
        
        explanations = [
            f"Based on your shopping history, we think you'll love {product.name} because it matches your preferences in the {product.category} category.",
            f"We're recommending {product.name} because users with similar tastes have enjoyed this product.",
            f"This {product.name} fits perfectly with your shopping patterns and preferences.",
            f"Based on your previous interactions, {product.name} aligns with your interests in {product.category} products."
        ]
        
        return explanations[hash(f"{user_id}_{product_id}") % len(explanations)]
    
    def generate_product_description(self, product_id):
        """Generate enhanced product description using LLM"""
        try:
            product = Product.query.get(product_id)
            if not product:
                return None
            
            if not self.client:
                return None
            
            context = f"""
            Product Name: {product.name}
            Current Description: {product.description}
            Category: {product.category}
            Brand: {product.brand or 'Unknown'}
            Price: ${product.price}
            Features: {product.features or {}}
            
            Please create an engaging, marketing-friendly description for this product that highlights its key features and benefits. Keep it concise (2-3 sentences) and appealing to potential customers.
            """
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional product copywriter who creates compelling, accurate product descriptions for e-commerce websites."
                    },
                    {
                        "role": "user",
                        "content": context
                    }
                ],
                max_tokens=200,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return None
