"""
Data Generator for E-Commerce Recommendation System
Generates realistic product catalog and user interaction data

Author: [Your Name]
Student ID: [Your ID]
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


class ECommerceDataGenerator:
    """Generate realistic e-commerce data for testing"""
    
    def __init__(self, n_products=500, n_users=1000, n_interactions=10000, seed=42):
        """
        Initialize data generator
        
        Args:
            n_products: Number of products to generate
            n_users: Number of users to generate
            n_interactions: Number of user-product interactions
            seed: Random seed for reproducibility
        """
        self.n_products = n_products
        self.n_users = n_users
        self.n_interactions = n_interactions
        random.seed(seed)
        np.random.seed(seed)
        
        # Product categories and attributes
        self.categories = {
            'Electronics': {
                'subcategories': ['Smartphones', 'Laptops', 'Tablets', 'Headphones', 
                                'Cameras', 'Smart Watches', 'Gaming Consoles'],
                'brands': ['Apple', 'Samsung', 'Sony', 'LG', 'Dell', 'HP', 'Lenovo'],
                'price_range': (50, 3000)
            },
            'Fashion': {
                'subcategories': ['Mens Clothing', 'Womens Clothing', 'Shoes', 
                                'Accessories', 'Bags', 'Watches', 'Jewelry'],
                'brands': ['Nike', 'Adidas', 'Zara', 'H&M', 'Levis', 'Gucci', 'Puma'],
                'price_range': (20, 500)
            },
            'Home & Kitchen': {
                'subcategories': ['Furniture', 'Kitchen Appliances', 'Bedding', 
                                'Decor', 'Storage', 'Lighting', 'Cookware'],
                'brands': ['IKEA', 'KitchenAid', 'Philips', 'Black+Decker', 
                          'Cuisinart', 'OXO', 'Lodge'],
                'price_range': (15, 1000)
            },
            'Beauty & Personal Care': {
                'subcategories': ['Skincare', 'Makeup', 'Haircare', 'Fragrances', 
                                'Bath & Body', 'Tools', 'Mens Grooming'],
                'brands': ['Loreal', 'Nivea', 'Dove', 'Gillette', 'Maybelline', 
                          'Olay', 'Neutrogena'],
                'price_range': (10, 200)
            },
            'Sports & Outdoors': {
                'subcategories': ['Fitness Equipment', 'Camping', 'Cycling', 
                                'Team Sports', 'Outdoor Clothing', 'Yoga', 'Swimming'],
                'brands': ['Nike', 'Adidas', 'Under Armour', 'Puma', 'Reebok', 
                          'The North Face', 'Columbia'],
                'price_range': (20, 800)
            },
            'Books': {
                'subcategories': ['Fiction', 'Non-Fiction', 'Science', 'History', 
                                'Biography', 'Self-Help', 'Cooking'],
                'brands': ['Penguin', 'HarperCollins', 'Random House', 'Scholastic', 
                          'Simon & Schuster', 'Macmillan', 'Hachette'],
                'price_range': (5, 50)
            }
        }
        
        self.adjectives = ['Premium', 'Pro', 'Ultra', 'Smart', 'Essential', 
                          'Classic', 'Modern', 'Deluxe', 'Advanced', 'Basic']
        
    def generate_products(self):
        """Generate product catalog"""
        print("Generating product catalog...")
        
        products = []
        product_id = 1
        
        for category, details in self.categories.items():
            n_category_products = self.n_products // len(self.categories)
            
            for _ in range(n_category_products):
                subcategory = random.choice(details['subcategories'])
                brand = random.choice(details['brands'])
                adjective = random.choice(self.adjectives)
                
                # Generate product name
                name = f"{brand} {adjective} {subcategory.split()[-1]}"
                
                # Generate price
                price = round(random.uniform(*details['price_range']), 2)
                
                # Generate rating
                rating = round(random.uniform(3.0, 5.0), 1)
                
                # Generate stock
                stock = random.randint(0, 500)
                
                # Generate description
                description = self._generate_description(category, subcategory, brand)
                
                products.append({
                    'product_id': product_id,
                    'name': name,
                    'category': category,
                    'subcategory': subcategory,
                    'brand': brand,
                    'price': price,
                    'rating': rating,
                    'stock': stock,
                    'description': description
                })
                
                product_id += 1
        
        products_df = pd.DataFrame(products)
        print(f"✓ Generated {len(products_df)} products")
        return products_df
    
    def generate_interactions(self, products_df):
        """Generate user-product interactions"""
        print("Generating user interactions...")
        
        interactions = []
        
        # Generate user preferences (each user has preferred categories)
        user_preferences = {}
        for user_id in range(1, self.n_users + 1):
            # Each user prefers 1-3 categories
            n_preferred = random.randint(1, 3)
            preferred_categories = random.sample(
                list(self.categories.keys()),
                n_preferred
            )
            user_preferences[user_id] = preferred_categories
        
        # Generate interactions
        for _ in range(self.n_interactions):
            user_id = random.randint(1, self.n_users)
            
            # 70% chance to interact with preferred category
            if random.random() < 0.7 and user_id in user_preferences:
                preferred_cats = user_preferences[user_id]
                products_subset = products_df[
                    products_df['category'].isin(preferred_cats)
                ]
            else:
                products_subset = products_df
            
            # Select random product
            if len(products_subset) > 0:
                product = products_subset.sample(1).iloc[0]
                
                # Generate interaction type and rating
                interaction_type = random.choices(
                    ['view', 'cart', 'purchase'],
                    weights=[0.6, 0.25, 0.15]
                )[0]
                
                # Rating based on product's average rating with some noise
                if interaction_type == 'purchase':
                    rating = max(1, min(5, int(
                        product['rating'] + random.uniform(-1, 1)
                    )))
                elif interaction_type == 'cart':
                    rating = max(1, min(5, int(
                        product['rating'] + random.uniform(-0.5, 0.5)
                    )))
                else:  # view
                    rating = 0  # No rating for views
                
                # Generate timestamp (last 6 months)
                days_ago = random.randint(0, 180)
                timestamp = datetime.now() - timedelta(days=days_ago)
                
                interactions.append({
                    'user_id': user_id,
                    'product_id': product['product_id'],
                    'interaction_type': interaction_type,
                    'rating': rating,
                    'timestamp': timestamp
                })
        
        interactions_df = pd.DataFrame(interactions)
        
        # Sort by timestamp
        interactions_df = interactions_df.sort_values('timestamp')
        
        print(f"✓ Generated {len(interactions_df)} interactions")
        print(f"  - Views: {len(interactions_df[interactions_df['interaction_type'] == 'view'])}")
        print(f"  - Cart additions: {len(interactions_df[interactions_df['interaction_type'] == 'cart'])}")
        print(f"  - Purchases: {len(interactions_df[interactions_df['interaction_type'] == 'purchase'])}")
        
        return interactions_df
    
    def _generate_description(self, category, subcategory, brand):
        """Generate product description"""
        templates = [
            f"High-quality {subcategory.lower()} from {brand}. Perfect for everyday use.",
            f"Experience premium quality with this {subcategory.lower()} by {brand}.",
            f"{brand}'s latest {subcategory.lower()} featuring advanced technology.",
            f"Top-rated {subcategory.lower()} designed for maximum performance.",
            f"Discover the perfect blend of style and functionality with {brand}."
        ]
        return random.choice(templates)
    
    def generate_and_save(self, output_dir='data'):
        """Generate and save all data"""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        # Generate products
        products_df = self.generate_products()
        products_path = f'{output_dir}/products.csv'
        products_df.to_csv(products_path, index=False)
        print(f"✓ Saved products to {products_path}")
        
        # Generate interactions
        interactions_df = self.generate_interactions(products_df)
        interactions_path = f'{output_dir}/interactions.csv'
        interactions_df.to_csv(interactions_path, index=False)
        print(f"✓ Saved interactions to {interactions_path}")
        
        # Generate summary statistics
        self._generate_statistics(products_df, interactions_df, output_dir)
        
        return products_df, interactions_df
    
    def _generate_statistics(self, products_df, interactions_df, output_dir):
        """Generate and save data statistics"""
        stats = {
            'Total Products': len(products_df),
            'Total Users': interactions_df['user_id'].nunique(),
            'Total Interactions': len(interactions_df),
            'Total Purchases': len(interactions_df[interactions_df['interaction_type'] == 'purchase']),
            'Average Product Price': f"${products_df['price'].mean():.2f}",
            'Average Product Rating': f"{products_df['rating'].mean():.2f}",
            'Categories': len(products_df['category'].unique()),
            'Date Range': f"{interactions_df['timestamp'].min().date()} to {interactions_df['timestamp'].max().date()}"
        }
        
        stats_df = pd.DataFrame([stats])
        stats_df.to_csv(f'{output_dir}/data_statistics.csv', index=False)
        
        print("\n=== Dataset Statistics ===")
        for key, value in stats.items():
            print(f"{key}: {value}")


if __name__ == "__main__":
    print("E-Commerce Data Generator")
    print("=" * 50)
    
    # Create generator
    generator = ECommerceDataGenerator(
        n_products=500,
        n_users=1000,
        n_interactions=10000,
        seed=42
    )
    
    # Generate and save data
    products_df, interactions_df = generator.generate_and_save('data')
    
    print("\n✓ Data generation complete!")
