import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from collections import defaultdict
import random
from models.product import Product
from models.user import User
from models.interaction import Interaction
from database import db

class RecommendationEngine:
    """Hybrid recommendation engine combining collaborative and content-based filtering"""
    
    def __init__(self):
        self.user_item_matrix = None
        self.product_features = None
        self.user_similarities = None
        self.product_similarities = None
        
    def _build_user_item_matrix(self):
        """Build user-item interaction matrix"""
        interactions = Interaction.query.all()
        
        if not interactions:
            return None
            
        # Create interaction dataframe
        data = []
        for interaction in interactions:
            weight = self._get_interaction_weight(interaction.interaction_type)
            data.append({
                'user_id': interaction.user_id,
                'product_id': interaction.product_id,
                'weight': weight,
                'rating': interaction.rating or 0
            })
        
        df = pd.DataFrame(data)
        
        # Create user-item matrix
        self.user_item_matrix = df.pivot_table(
            index='user_id', 
            columns='product_id', 
            values='weight', 
            fill_value=0
        )
        
        return self.user_item_matrix
    
    def _get_interaction_weight(self, interaction_type):
        """Get weight for different interaction types"""
        weights = {
            'view': 1,
            'like': 3,
            'purchase': 5,
            'rating': 2
        }
        return weights.get(interaction_type, 1)
    
    def _build_product_features(self):
        """Build product feature matrix using TF-IDF"""
        products = Product.query.all()
        
        if not products:
            return None
            
        # Create product descriptions combining name, description, and features
        product_texts = []
        product_ids = []
        
        for product in products:
            text_parts = [product.name or '', product.description or '']
            
            # Add features to text
            if product.features:
                for key, value in product.features.items():
                    if isinstance(value, str):
                        text_parts.append(f"{key}: {value}")
                    elif isinstance(value, (list, dict)):
                        text_parts.append(f"{key}: {str(value)}")
            
            # Add category and brand
            text_parts.extend([product.category or '', product.brand or ''])
            
            product_texts.append(' '.join(text_parts))
            product_ids.append(product.id)
        
        # Create TF-IDF matrix
        vectorizer = TfidfVectorizer(max_features=100, stop_words='english')
        tfidf_matrix = vectorizer.fit_transform(product_texts)
        
        # Store product features
        self.product_features = pd.DataFrame(
            tfidf_matrix.toarray(),
            index=product_ids,
            columns=vectorizer.get_feature_names_out()
        )
        
        return self.product_features
    
    def _calculate_user_similarities(self):
        """Calculate user-to-user similarities"""
        if self.user_item_matrix is None:
            return None
            
        # Use cosine similarity
        self.user_similarities = pd.DataFrame(
            cosine_similarity(self.user_item_matrix),
            index=self.user_item_matrix.index,
            columns=self.user_item_matrix.index
        )
        
        return self.user_similarities
    
    def _calculate_product_similarities(self):
        """Calculate product-to-product similarities"""
        if self.product_features is None:
            return None
            
        self.product_similarities = pd.DataFrame(
            cosine_similarity(self.product_features),
            index=self.product_features.index,
            columns=self.product_features.index
        )
        
        return self.product_similarities
    
    def collaborative_filtering(self, user_id, n_recommendations=10):
        """Collaborative filtering recommendations"""
        if self.user_item_matrix is None or user_id not in self.user_item_matrix.index:
            return []
        
        # Find similar users
        if self.user_similarities is None:
            self._calculate_user_similarities()
        
        user_similarities = self.user_similarities.loc[user_id].drop(user_id)
        similar_users = user_similarities.nlargest(10).index
        
        # Get products liked by similar users
        user_interactions = set(self.user_item_matrix.loc[user_id][self.user_item_matrix.loc[user_id] > 0].index)
        
        recommendations = defaultdict(float)
        
        for similar_user in similar_users:
            similarity = self.user_similarities.loc[user_id, similar_user]
            similar_user_interactions = self.user_item_matrix.loc[similar_user]
            
            for product_id in similar_user_interactions.index:
                if product_id not in user_interactions and similar_user_interactions[product_id] > 0:
                    recommendations[product_id] += similarity * similar_user_interactions[product_id]
        
        # Sort by score and return top recommendations
        sorted_recommendations = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
        
        return [{'product_id': pid, 'score': score, 'method': 'collaborative'} 
                for pid, score in sorted_recommendations[:n_recommendations]]
    
    def content_based_filtering(self, user_id, n_recommendations=10):
        """Content-based filtering recommendations"""
        # Get user's liked products
        user_interactions = Interaction.query.filter_by(user_id=user_id).all()
        liked_products = [i.product_id for i in user_interactions if i.interaction_type in ['like', 'purchase']]
        
        if not liked_products or self.product_similarities is None:
            return []
        
        # Calculate average similarity to liked products
        recommendations = defaultdict(float)
        
        for liked_product in liked_products:
            if liked_product in self.product_similarities.index:
                similarities = self.product_similarities.loc[liked_product]
                
                for product_id, similarity in similarities.items():
                    if product_id not in liked_products:
                        recommendations[product_id] += similarity
        
        # Normalize by number of liked products
        for product_id in recommendations:
            recommendations[product_id] /= len(liked_products)
        
        # Sort by score and return top recommendations
        sorted_recommendations = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
        
        return [{'product_id': pid, 'score': score, 'method': 'content_based'} 
                for pid, score in sorted_recommendations[:n_recommendations]]
    
    def popularity_based_filtering(self, user_id, n_recommendations=10):
        """Popularity-based recommendations"""
        # Get most popular products (by interaction count)
        interactions = Interaction.query.all()
        
        product_popularity = defaultdict(int)
        user_interactions = set(i.product_id for i in interactions if i.user_id == user_id)
        
        # If no interactions exist, return all products with equal popularity
        if not interactions:
            products = Product.query.all()
            for product in products:
                if product.id not in user_interactions:
                    product_popularity[product.id] = 1
        else:
            for interaction in interactions:
                if interaction.product_id not in user_interactions:
                    product_popularity[interaction.product_id] += self._get_interaction_weight(interaction.interaction_type)
        
        # If no products found, get all products
        if not product_popularity:
            products = Product.query.all()
            for product in products:
                product_popularity[product.id] = 1
        
        # Sort by popularity
        sorted_popularity = sorted(product_popularity.items(), key=lambda x: x[1], reverse=True)
        
        return [{'product_id': pid, 'score': score, 'method': 'popularity'} 
                for pid, score in sorted_popularity[:n_recommendations]]
    
    def get_recommendations(self, user_id, n_recommendations=10):
        """Get hybrid recommendations combining multiple methods"""
        # Always rebuild matrices to get fresh data
        self.user_item_matrix = None
        self.product_features = None
        self.user_similarities = None
        self.product_similarities = None
        
        self._build_user_item_matrix()
        self._build_product_features()
        
        # Get recommendations from different methods
        collab_recs = self.collaborative_filtering(user_id, n_recommendations)
        content_recs = self.content_based_filtering(user_id, n_recommendations)
        popularity_recs = self.popularity_based_filtering(user_id, n_recommendations)
        
        # If no recommendations from any method, fall back to random products
        if not collab_recs and not content_recs and not popularity_recs:
            return self._get_fallback_recommendations(user_id, n_recommendations)
        
        # Combine and deduplicate recommendations
        all_recommendations = {}
        
        # Weight different methods with some randomness
        base_weights = {
            'collaborative': 0.4,
            'content_based': 0.4,
            'popularity': 0.2
        }
        
        # Add some randomness to weights to vary recommendations
        method_weights = {}
        for method, weight in base_weights.items():
            method_weights[method] = weight + random.uniform(-0.1, 0.1)
        
        # Normalize weights
        total_weight = sum(method_weights.values())
        method_weights = {k: v/total_weight for k, v in method_weights.items()}
        
        for rec in collab_recs + content_recs + popularity_recs:
            product_id = rec['product_id']
            method = rec['method']
            score = rec['score']
            
            if product_id not in all_recommendations:
                all_recommendations[product_id] = {
                    'product_id': product_id,
                    'score': 0,
                    'methods': [],
                    'reasons': []
                }
            
            # Add some randomness to the score to vary recommendations
            random_factor = random.uniform(0.8, 1.2)
            weighted_score = score * method_weights[method] * random_factor
            all_recommendations[product_id]['score'] += weighted_score
            all_recommendations[product_id]['methods'].append(method)
            all_recommendations[product_id]['reasons'].append(f"{method} (score: {score:.2f})")
        
        # Sort by combined score
        sorted_recommendations = sorted(
            all_recommendations.values(), 
            key=lambda x: x['score'], 
            reverse=True
        )
        
        # Get product details for top recommendations
        final_recommendations = []
        for rec in sorted_recommendations[:n_recommendations]:
            product = Product.query.get(rec['product_id'])
            if product:
                final_recommendations.append({
                    'product_id': rec['product_id'],
                    'product': product.to_dict(),
                    'score': rec['score'],
                    'methods': rec['methods'],
                    'reason': f"Recommended based on: {', '.join(rec['methods'])}"
                })
        
        # Add timestamp to each recommendation
        from datetime import datetime
        timestamp = datetime.now().isoformat()
        
        for rec in final_recommendations:
            rec['generated_at'] = timestamp
        
        return final_recommendations
    
    def _get_fallback_recommendations(self, user_id, n_recommendations):
        """Fallback recommendations when no other method works"""
        # Get all products
        products = Product.query.all()
        
        if not products:
            return []
        
        # Get user's interaction history to exclude already interacted products
        user_interactions = Interaction.query.filter_by(user_id=user_id).all()
        interacted_product_ids = {i.product_id for i in user_interactions}
        
        # Filter out products user has already interacted with
        available_products = [p for p in products if p.id not in interacted_product_ids]
        
        # If user has interacted with all products, just return random products
        if not available_products:
            available_products = products
        
        # Randomly select products
        selected_products = random.sample(available_products, min(n_recommendations, len(available_products)))
        
        # Create recommendations with random scores
        recommendations = []
        for i, product in enumerate(selected_products):
            recommendations.append({
                'product_id': product.id,
                'product': product.to_dict(),
                'score': random.uniform(0.5, 0.9),
                'methods': ['random'],
                'reason': 'Recommended based on: random selection',
                'generated_at': datetime.now().isoformat()
            })
        
        return recommendations
