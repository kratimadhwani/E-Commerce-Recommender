from datetime import datetime
from database import db

class Interaction(db.Model):
    """User interaction model"""
    __tablename__ = 'interactions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    interaction_type = db.Column(db.String(50), nullable=False)  # 'view', 'like', 'purchase', 'rating'
    rating = db.Column(db.Float)  # Rating from 1-5
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Ensure unique user-product interactions for certain types
    __table_args__ = (
        db.UniqueConstraint('user_id', 'product_id', 'interaction_type', name='unique_user_product_interaction'),
    )
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_id': self.product_id,
            'interaction_type': self.interaction_type,
            'rating': self.rating,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }
    
    def __repr__(self):
        return f'<Interaction {self.user_id}-{self.product_id}-{self.interaction_type}>'
