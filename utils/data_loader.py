import csv
import random
from datetime import datetime, timedelta
from models.product import Product
from models.user import User
from models.interaction import Interaction
from database import db

def load_sample_data():
    """Load sample products and user interactions"""
    
    # Clear existing data
    db.drop_all()
    db.create_all()
    
    # Sample products - Expanded dataset
    products_data = [
        # Electronics
        {
            'name': 'Wireless Bluetooth Headphones',
            'description': 'High-quality wireless headphones with noise cancellation',
            'price': 199.99,
            'category': 'Electronics',
            'brand': 'TechSound',
            'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400',
            'features': {'wireless': True, 'noise_cancellation': True, 'battery_life': '30 hours'}
        },
        {
            'name': 'Smart Fitness Tracker',
            'description': 'Advanced fitness tracker with heart rate monitoring and GPS',
            'price': 149.99,
            'category': 'Electronics',
            'brand': 'FitTech',
            'image_url': 'https://images.unsplash.com/photo-1544117519-31a4b719223d?w=400',
            'features': {'heart_rate': True, 'gps': True, 'waterproof': True, 'battery_life': '7 days'}
        },
        {
            'name': 'Wireless Charging Pad',
            'description': 'Fast wireless charging pad compatible with all Qi-enabled devices',
            'price': 39.99,
            'category': 'Electronics',
            'brand': 'ChargeTech',
            'image_url': 'https://images.unsplash.com/photo-1583394838336-acd977736f90?w=400',
            'features': {'qi_compatible': True, 'fast_charging': True, 'led_indicator': True}
        },
        {
            'name': 'Bluetooth Speaker',
            'description': 'Portable Bluetooth speaker with 360-degree sound',
            'price': 89.99,
            'category': 'Electronics',
            'brand': 'SoundWave',
            'image_url': 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400',
            'features': {'portable': True, '360_sound': True, 'battery_life': '12 hours'}
        },
        {
            'name': '4K Smart TV',
            'description': '55-inch 4K Ultra HD Smart TV with HDR and voice control',
            'price': 599.99,
            'category': 'Electronics',
            'brand': 'VisionTech',
            'image_url': 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=400',
            'features': {'screen_size': '55 inch', 'resolution': '4K', 'smart_tv': True, 'hdr': True}
        },
        {
            'name': 'Gaming Laptop',
            'description': 'High-performance gaming laptop with RTX graphics',
            'price': 1299.99,
            'category': 'Electronics',
            'brand': 'GameMax',
            'image_url': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=400',
            'features': {'gpu': 'RTX 4060', 'ram': '16GB', 'storage': '512GB SSD', 'refresh_rate': '144Hz'}
        },
        {
            'name': 'Smartphone',
            'description': 'Latest flagship smartphone with advanced camera system',
            'price': 899.99,
            'category': 'Electronics',
            'brand': 'PhoneTech',
            'image_url': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400',
            'features': {'camera': '108MP', 'storage': '256GB', 'battery_life': '2 days', 'waterproof': True}
        },
        {
            'name': 'Tablet Computer',
            'description': '10-inch tablet perfect for work and entertainment',
            'price': 399.99,
            'category': 'Electronics',
            'brand': 'TabPro',
            'image_url': 'https://images.unsplash.com/photo-1561154464-82e9adf32764?w=400',
            'features': {'screen_size': '10 inch', 'storage': '128GB', 'battery_life': '10 hours', 'stylus': True}
        },
        
        # Clothing
        {
            'name': 'Organic Cotton T-Shirt',
            'description': 'Comfortable organic cotton t-shirt in various colors',
            'price': 29.99,
            'category': 'Clothing',
            'brand': 'EcoWear',
            'image_url': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400',
            'features': {'material': 'organic cotton', 'colors': ['white', 'black', 'blue'], 'sizes': ['S', 'M', 'L', 'XL']}
        },
        {
            'name': 'Denim Jeans',
            'description': 'Classic blue denim jeans with stretch comfort',
            'price': 79.99,
            'category': 'Clothing',
            'brand': 'DenimCo',
            'image_url': 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=400',
            'features': {'material': 'denim', 'fit': 'slim', 'sizes': ['28-38'], 'stretch': True}
        },
        {
            'name': 'Winter Jacket',
            'description': 'Warm winter jacket with water-resistant outer shell',
            'price': 149.99,
            'category': 'Clothing',
            'brand': 'WinterGear',
            'image_url': 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400',
            'features': {'waterproof': True, 'insulation': 'down', 'hood': True, 'pockets': 4}
        },
        {
            'name': 'Running Shorts',
            'description': 'Lightweight running shorts with moisture-wicking fabric',
            'price': 34.99,
            'category': 'Clothing',
            'brand': 'RunGear',
            'image_url': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=400',
            'features': {'material': 'polyester', 'moisture_wicking': True, 'sizes': ['S', 'M', 'L', 'XL']}
        },
        {
            'name': 'Dress Shirt',
            'description': 'Professional dress shirt in classic white',
            'price': 59.99,
            'category': 'Clothing',
            'brand': 'FormalWear',
            'image_url': 'https://images.unsplash.com/photo-1594938298605-c8158b4dae35?w=400',
            'features': {'material': 'cotton', 'fit': 'slim', 'collar': 'button-down', 'sizes': ['S', 'M', 'L', 'XL']}
        },
        
        # Sports & Fitness
        {
            'name': 'Stainless Steel Water Bottle',
            'description': 'Insulated stainless steel water bottle keeps drinks cold for 24 hours',
            'price': 24.99,
            'category': 'Sports',
            'brand': 'HydroMax',
            'image_url': 'https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=400',
            'features': {'insulated': True, 'capacity': '32oz', 'material': 'stainless steel'}
        },
        {
            'name': 'Running Shoes',
            'description': 'Lightweight running shoes with excellent cushioning',
            'price': 129.99,
            'category': 'Sports',
            'brand': 'RunFast',
            'image_url': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400',
            'features': {'weight': 'lightweight', 'cushioning': 'excellent', 'sizes': ['7-12']}
        },
        {
            'name': 'Yoga Mat',
            'description': 'Non-slip yoga mat perfect for all types of yoga practice',
            'price': 49.99,
            'category': 'Sports',
            'brand': 'ZenYoga',
            'image_url': 'https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?w=400',
            'features': {'non_slip': True, 'thickness': '6mm', 'material': 'eco-friendly'}
        },
        {
            'name': 'Dumbbell Set',
            'description': 'Adjustable dumbbell set for home workouts',
            'price': 199.99,
            'category': 'Sports',
            'brand': 'FitGear',
            'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
            'features': {'weight_range': '5-50lbs', 'adjustable': True, 'material': 'cast iron'}
        },
        {
            'name': 'Basketball',
            'description': 'Official size basketball for indoor and outdoor play',
            'price': 34.99,
            'category': 'Sports',
            'brand': 'BallPro',
            'image_url': 'https://images.unsplash.com/photo-1546519638-68e109498ffc?w=400',
            'features': {'size': 'official', 'material': 'leather', 'indoor_outdoor': True}
        },
        {
            'name': 'Tennis Racket',
            'description': 'Professional tennis racket with carbon fiber frame',
            'price': 179.99,
            'category': 'Sports',
            'brand': 'RacketPro',
            'image_url': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=400',
            'features': {'material': 'carbon fiber', 'weight': '300g', 'grip_size': '4 3/8'}
        },
        
        # Home & Kitchen
        {
            'name': 'Ceramic Coffee Mug',
            'description': 'Handcrafted ceramic coffee mug perfect for morning coffee',
            'price': 19.99,
            'category': 'Home',
            'brand': 'ArtisanMugs',
            'image_url': 'https://images.unsplash.com/photo-1514228742587-6b1558fcf93a?w=400',
            'features': {'material': 'ceramic', 'capacity': '12oz', 'dishwasher_safe': True}
        },
        {
            'name': 'Air Fryer',
            'description': 'Digital air fryer for healthy cooking with minimal oil',
            'price': 89.99,
            'category': 'Home',
            'brand': 'CookSmart',
            'image_url': 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=400',
            'features': {'capacity': '4L', 'temperature_range': '80-200°C', 'timer': '60 min'}
        },
        {
            'name': 'Blender',
            'description': 'High-speed blender for smoothies and food preparation',
            'price': 79.99,
            'category': 'Home',
            'brand': 'BlendPro',
            'image_url': 'https://images.unsplash.com/photo-1585515655859-8a7b4a2b8a0e?w=400',
            'features': {'power': '1000W', 'capacity': '1.5L', 'speeds': 5, 'glass_jar': True}
        },
        {
            'name': 'Throw Pillow',
            'description': 'Decorative throw pillow with soft velvet cover',
            'price': 24.99,
            'category': 'Home',
            'brand': 'HomeDecor',
            'image_url': 'https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=400',
            'features': {'material': 'velvet', 'size': '18x18 inch', 'colors': ['navy', 'gray', 'beige']}
        },
        {
            'name': 'Desk Lamp',
            'description': 'LED desk lamp with adjustable brightness and color temperature',
            'price': 49.99,
            'category': 'Home',
            'brand': 'LightPro',
            'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
            'features': {'led': True, 'adjustable': True, 'usb_port': True, 'touch_control': True}
        },
        
        # Accessories
        {
            'name': 'Leather Wallet',
            'description': 'Genuine leather wallet with RFID blocking technology',
            'price': 79.99,
            'category': 'Accessories',
            'brand': 'LeatherCraft',
            'image_url': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400',
            'features': {'material': 'genuine leather', 'rfid_blocking': True, 'card_slots': 8}
        },
        {
            'name': 'Sunglasses',
            'description': 'Polarized sunglasses with UV protection',
            'price': 129.99,
            'category': 'Accessories',
            'brand': 'SunStyle',
            'image_url': 'https://images.unsplash.com/photo-1511499767150-a48a237f0cfe?w=400',
            'features': {'polarized': True, 'uv_protection': '100%', 'material': 'acetate'}
        },
        {
            'name': 'Watch',
            'description': 'Classic analog watch with leather strap',
            'price': 199.99,
            'category': 'Accessories',
            'brand': 'TimeCraft',
            'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400',
            'features': {'movement': 'automatic', 'water_resistant': '50m', 'strap': 'leather'}
        },
        {
            'name': 'Backpack',
            'description': 'Durable backpack for work and travel',
            'price': 89.99,
            'category': 'Accessories',
            'brand': 'PackPro',
            'image_url': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400',
            'features': {'capacity': '25L', 'laptop_compartment': True, 'water_resistant': True}
        },
        
        # Books & Media
        {
            'name': 'Programming Book',
            'description': 'Comprehensive guide to modern web development',
            'price': 49.99,
            'category': 'Books',
            'brand': 'TechBooks',
            'image_url': 'https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400',
            'features': {'pages': 500, 'format': 'paperback', 'language': 'English'}
        },
        {
            'name': 'Cookbook',
            'description': 'Healthy recipes for everyday cooking',
            'price': 29.99,
            'category': 'Books',
            'brand': 'CookBooks',
            'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
            'features': {'recipes': 200, 'format': 'hardcover', 'cuisine': 'international'}
        },
        
        # Beauty & Personal Care
        {
            'name': 'Skincare Set',
            'description': 'Complete skincare routine with cleanser, toner, and moisturizer',
            'price': 79.99,
            'category': 'Beauty',
            'brand': 'SkinCare',
            'image_url': 'https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=400',
            'features': {'skin_type': 'all', 'cruelty_free': True, 'organic': True}
        },
        {
            'name': 'Hair Dryer',
            'description': 'Professional hair dryer with ionic technology',
            'price': 89.99,
            'category': 'Beauty',
            'brand': 'HairPro',
            'image_url': 'https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?w=400',
            'features': {'power': '1875W', 'ionic': True, 'attachments': 3, 'cord_length': '9ft'}
        }
    ]
    
    # Create products
    products = []
    for product_data in products_data:
        product = Product(**product_data)
        db.session.add(product)
        products.append(product)
    
    db.session.commit()
    
    # Sample users with diverse preferences
    users_data = [
        {'name': 'Alice Johnson', 'email': 'alice@example.com', 'preferences': {'categories': ['Electronics', 'Sports'], 'price_range': [50, 200], 'brands': ['TechSound', 'FitTech']}},
        {'name': 'Bob Smith', 'email': 'bob@example.com', 'preferences': {'categories': ['Clothing', 'Accessories'], 'price_range': [20, 100], 'brands': ['EcoWear', 'LeatherCraft']}},
        {'name': 'Carol Davis', 'email': 'carol@example.com', 'preferences': {'categories': ['Home', 'Sports'], 'price_range': [30, 150], 'brands': ['ArtisanMugs', 'ZenYoga']}},
        {'name': 'David Wilson', 'email': 'david@example.com', 'preferences': {'categories': ['Electronics'], 'price_range': [100, 300], 'brands': ['GameMax', 'VisionTech']}},
        {'name': 'Eva Brown', 'email': 'eva@example.com', 'preferences': {'categories': ['Clothing', 'Accessories', 'Home'], 'price_range': [15, 80], 'brands': ['EcoWear', 'HomeDecor']}},
        {'name': 'Frank Miller', 'email': 'frank@example.com', 'preferences': {'categories': ['Sports', 'Electronics'], 'price_range': [40, 180], 'brands': ['RunFast', 'FitGear']}},
        {'name': 'Grace Lee', 'email': 'grace@example.com', 'preferences': {'categories': ['Home', 'Accessories'], 'price_range': [25, 120], 'brands': ['CookSmart', 'LightPro']}},
        {'name': 'Henry Taylor', 'email': 'henry@example.com', 'preferences': {'categories': ['Electronics', 'Sports'], 'price_range': [60, 250], 'brands': ['SoundWave', 'RacketPro']}},
        {'name': 'Isabella Garcia', 'email': 'isabella@example.com', 'preferences': {'categories': ['Beauty', 'Books'], 'price_range': [20, 100], 'brands': ['SkinCare', 'TechBooks']}},
        {'name': 'James Anderson', 'email': 'james@example.com', 'preferences': {'categories': ['Electronics', 'Accessories'], 'price_range': [80, 300], 'brands': ['PhoneTech', 'TimeCraft']}},
        {'name': 'Katherine White', 'email': 'katherine@example.com', 'preferences': {'categories': ['Clothing', 'Beauty'], 'price_range': [30, 150], 'brands': ['DenimCo', 'HairPro']}},
        {'name': 'Michael Chen', 'email': 'michael@example.com', 'preferences': {'categories': ['Sports', 'Books'], 'price_range': [25, 120], 'brands': ['BallPro', 'CookBooks']}},
        {'name': 'Olivia Martinez', 'email': 'olivia@example.com', 'preferences': {'categories': ['Home', 'Electronics'], 'price_range': [40, 200], 'brands': ['BlendPro', 'TabPro']}},
        {'name': 'Peter Thompson', 'email': 'peter@example.com', 'preferences': {'categories': ['Accessories', 'Sports'], 'price_range': [50, 180], 'brands': ['SunStyle', 'HydroMax']}},
        {'name': 'Rachel Green', 'email': 'rachel@example.com', 'preferences': {'categories': ['Clothing', 'Home'], 'price_range': [35, 120], 'brands': ['WinterGear', 'ArtisanMugs']}}
    ]
    
    # Create users
    users = []
    for user_data in users_data:
        user = User(**user_data)
        db.session.add(user)
        users.append(user)
    
    db.session.commit()
    
    # Generate sample interactions
    interaction_types = ['view', 'like', 'purchase', 'rating']
    
    for user in users:
        # Each user interacts with 5-15 products, but not more than available products
        num_interactions = min(random.randint(5, 15), len(products))
        interacted_products = random.sample(products, num_interactions)
        
        for product in interacted_products:
            # Generate multiple interactions per product
            num_product_interactions = random.randint(1, 3)
            product_interactions = random.sample(interaction_types, num_product_interactions)
            
            for interaction_type in product_interactions:
                interaction = Interaction(
                    user_id=user.id,
                    product_id=product.id,
                    interaction_type=interaction_type,
                    rating=random.uniform(3.0, 5.0) if interaction_type == 'rating' else None,
                    timestamp=datetime.now() - timedelta(days=random.randint(1, 30))
                )
                db.session.add(interaction)
    
    db.session.commit()
    
    print(f"Loaded {len(products)} products and {len(users)} users with sample interactions")
