"""
E-Commerce Product Recommendation System
Main Recommendation Engine

Author: [Your Name]
Student ID: [Your ID]
Module: ST5000CEM - Introduction to Artificial Intelligence
"""

import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import MinMaxScaler
from scipy.sparse import csr_matrix
from sklearn.neighbors import NearestNeighbors
import warnings
warnings.filterwarnings('ignore')


class CollaborativeFiltering:
    """
    Collaborative Filtering Recommendation System
    Uses user-item interaction matrix to find similar users/items
    """
    
    def __init__(self, n_neighbors=10):
        self.n_neighbors = n_neighbors
        self.model = None
        self.user_item_matrix = None
        self.products_df = None
        
    def fit(self, interactions_df, products_df):
        """
        Train the collaborative filtering model
        
        Args:
            interactions_df: DataFrame with columns [user_id, product_id, rating]
            products_df: DataFrame with product information
        """
        self.products_df = products_df
        
        # Create user-item matrix
        self.user_item_matrix = interactions_df.pivot_table(
            index='user_id',
            columns='product_id',
            values='rating',
            fill_value=0
        )
        
        # Convert to sparse matrix for efficiency
        sparse_matrix = csr_matrix(self.user_item_matrix.values)
        
        # Train KNN model
        self.model = NearestNeighbors(
            metric='cosine',
            algorithm='brute',
            n_neighbors=self.n_neighbors
        )
        self.model.fit(sparse_matrix)
        
        print(f"✓ Collaborative Filtering trained on {len(self.user_item_matrix)} users")
        
    def recommend(self, user_id, n_recommendations=5):
        """
        Get product recommendations for a user
        
        Args:
            user_id: User ID to get recommendations for
            n_recommendations: Number of products to recommend
            
        Returns:
            List of recommended product IDs with scores
        """
        if user_id not in self.user_item_matrix.index:
            return self._recommend_popular(n_recommendations)
        
        # Get user's interaction vector
        user_idx = self.user_item_matrix.index.get_loc(user_id)
        user_vector = self.user_item_matrix.iloc[user_idx].values.reshape(1, -1)
        
        # Find similar users
        distances, indices = self.model.kneighbors(
            user_vector,
            n_neighbors=self.n_neighbors + 1
        )
        
        # Get products liked by similar users
        similar_users_indices = indices.flatten()[1:]
        
        # Aggregate ratings from similar users
        recommendations = {}
        for idx in similar_users_indices:
            similar_user_ratings = self.user_item_matrix.iloc[idx]
            for product_id, rating in similar_user_ratings.items():
                if rating > 0 and self.user_item_matrix.iloc[user_idx][product_id] == 0:
                    if product_id not in recommendations:
                        recommendations[product_id] = []
                    recommendations[product_id].append(rating)
        
        # Calculate average ratings
        product_scores = {
            pid: np.mean(ratings) 
            for pid, ratings in recommendations.items()
        }
        
        # Sort by score
        sorted_recommendations = sorted(
            product_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )[:n_recommendations]
        
        return [
            {
                'product_id': pid,
                'score': score,
                'method': 'Collaborative Filtering'
            }
            for pid, score in sorted_recommendations
        ]
    
    def _recommend_popular(self, n_recommendations):
        """Fallback: recommend most popular products"""
        popular_products = self.user_item_matrix.sum(axis=0).sort_values(ascending=False)
        return [
            {
                'product_id': pid,
                'score': score / self.user_item_matrix.shape[0],
                'method': 'Popular Items (Fallback)'
            }
            for pid, score in popular_products.head(n_recommendations).items()
        ]


class ContentBasedFiltering:
    """
    Content-Based Filtering Recommendation System
    Uses product features to find similar items
    """
    
    def __init__(self):
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2)
        )
        self.product_features = None
        self.products_df = None
        self.similarity_matrix = None
        
    def fit(self, products_df):
        """
        Train content-based model using product features
        
        Args:
            products_df: DataFrame with columns [product_id, name, category, description]
        """
        self.products_df = products_df.copy()
        
        # Combine text features
        self.products_df['combined_features'] = (
            self.products_df['name'].fillna('') + ' ' +
            self.products_df['category'].fillna('') + ' ' +
            self.products_df['description'].fillna('')
        )
        
        # Create TF-IDF features
        self.product_features = self.tfidf_vectorizer.fit_transform(
            self.products_df['combined_features']
        )
        
        # Calculate similarity matrix
        self.similarity_matrix = cosine_similarity(self.product_features)
        
        print(f"✓ Content-Based Filtering trained on {len(products_df)} products")
        
    def recommend(self, product_id, n_recommendations=5):
        """
        Get similar products based on content
        
        Args:
            product_id: Product ID to find similar items for
            n_recommendations: Number of products to recommend
            
        Returns:
            List of recommended product IDs with similarity scores
        """
        if product_id not in self.products_df['product_id'].values:
            return []
        
        # Get product index
        idx = self.products_df[
            self.products_df['product_id'] == product_id
        ].index[0]
        
        # Get similarity scores
        similarity_scores = list(enumerate(self.similarity_matrix[idx]))
        
        # Sort by similarity
        similarity_scores = sorted(
            similarity_scores,
            key=lambda x: x[1],
            reverse=True
        )[1:n_recommendations + 1]  # Exclude the product itself
        
        # Get product IDs
        recommendations = []
        for idx, score in similarity_scores:
            recommendations.append({
                'product_id': self.products_df.iloc[idx]['product_id'],
                'score': float(score),
                'method': 'Content-Based Filtering'
            })
        
        return recommendations
    
    def recommend_for_user(self, user_purchased_products, n_recommendations=5):
        """
        Recommend products based on user's purchase history
        
        Args:
            user_purchased_products: List of product IDs user has purchased
            n_recommendations: Number of products to recommend
            
        Returns:
            List of recommended products
        """
        all_recommendations = {}
        
        # Get recommendations for each purchased product
        for product_id in user_purchased_products:
            recommendations = self.recommend(product_id, n_recommendations * 2)
            for rec in recommendations:
                pid = rec['product_id']
                if pid not in user_purchased_products:
                    if pid not in all_recommendations:
                        all_recommendations[pid] = []
                    all_recommendations[pid].append(rec['score'])
        
        # Aggregate scores
        aggregated = [
            {
                'product_id': pid,
                'score': np.mean(scores),
                'method': 'Content-Based (User History)'
            }
            for pid, scores in all_recommendations.items()
        ]
        
        # Sort and return top N
        aggregated = sorted(aggregated, key=lambda x: x['score'], reverse=True)
        return aggregated[:n_recommendations]


class HybridRecommender:
    """
    Hybrid Recommendation System
    Combines Collaborative and Content-Based filtering
    """
    
    def __init__(self, cf_weight=0.6, cb_weight=0.4):
        """
        Initialize hybrid recommender
        
        Args:
            cf_weight: Weight for collaborative filtering (0-1)
            cb_weight: Weight for content-based filtering (0-1)
        """
        self.cf_weight = cf_weight
        self.cb_weight = cb_weight
        self.cf_model = CollaborativeFiltering()
        self.cb_model = ContentBasedFiltering()
        self.scaler = MinMaxScaler()
        
    def fit(self, interactions_df, products_df):
        """
        Train both collaborative and content-based models
        
        Args:
            interactions_df: User-product interactions
            products_df: Product information
        """
        print("\n=== Training Hybrid Recommendation System ===")
        self.cf_model.fit(interactions_df, products_df)
        self.cb_model.fit(products_df)
        print("✓ Hybrid system ready\n")
        
    def recommend(self, user_id, interactions_df, n_recommendations=5):
        """
        Get hybrid recommendations for a user
        
        Args:
            user_id: User ID
            interactions_df: User interaction data
            n_recommendations: Number of recommendations
            
        Returns:
            Combined recommendations from both methods
        """
        # Get collaborative filtering recommendations
        cf_recs = self.cf_model.recommend(user_id, n_recommendations * 2)
        
        # Get content-based recommendations
        user_products = interactions_df[
            interactions_df['user_id'] == user_id
        ]['product_id'].tolist()
        
        if user_products:
            cb_recs = self.cb_model.recommend_for_user(
                user_products,
                n_recommendations * 2
            )
        else:
            cb_recs = []
        
        # Combine recommendations
        combined_scores = {}
        
        # Add CF scores
        for rec in cf_recs:
            pid = rec['product_id']
            combined_scores[pid] = {
                'cf_score': rec['score'],
                'cb_score': 0.0
            }
        
        # Add CB scores
        for rec in cb_recs:
            pid = rec['product_id']
            if pid not in combined_scores:
                combined_scores[pid] = {
                    'cf_score': 0.0,
                    'cb_score': rec['score']
                }
            else:
                combined_scores[pid]['cb_score'] = rec['score']
        
        # Calculate hybrid scores
        final_recommendations = []
        for pid, scores in combined_scores.items():
            hybrid_score = (
                self.cf_weight * scores['cf_score'] +
                self.cb_weight * scores['cb_score']
            )
            final_recommendations.append({
                'product_id': pid,
                'score': hybrid_score,
                'cf_score': scores['cf_score'],
                'cb_score': scores['cb_score'],
                'method': 'Hybrid (CF + CB)'
            })
        
        # Sort by hybrid score
        final_recommendations = sorted(
            final_recommendations,
            key=lambda x: x['score'],
            reverse=True
        )[:n_recommendations]
        
        return final_recommendations


class RecommendationSystem:
    """
    Main Recommendation System Class
    Provides interface for all recommendation methods
    """
    
    def __init__(self):
        self.hybrid_model = HybridRecommender(cf_weight=0.6, cb_weight=0.4)
        self.products_df = None
        self.interactions_df = None
        self.is_trained = False
        
    def load_data(self, products_path, interactions_path):
        """Load product and interaction data"""
        print("Loading data...")
        self.products_df = pd.read_csv(products_path)
        self.interactions_df = pd.read_csv(interactions_path)
        print(f"✓ Loaded {len(self.products_df)} products")
        print(f"✓ Loaded {len(self.interactions_df)} interactions")
        
    def train(self):
        """Train all recommendation models"""
        if self.products_df is None or self.interactions_df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        self.hybrid_model.fit(self.interactions_df, self.products_df)
        self.is_trained = True
        
    def get_recommendations_from_products(self, product_ids, n_recommendations=5):
        """
        Get recommendations based on products user has purchased
        
        Args:
            product_ids: List of product IDs user has purchased
            n_recommendations: Number of recommendations
            
        Returns:
            DataFrame with recommended products
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        # Validate product IDs
        valid_products = []
        for pid in product_ids:
            if pid in self.products_df['product_id'].values:
                valid_products.append(pid)
        
        if not valid_products:
            raise ValueError("None of the provided product IDs are valid")
        
        # Get similar products using content-based filtering
        recommendations = self.hybrid_model.cb_model.recommend_for_user(
            valid_products,
            n_recommendations
        )
        
        # Enrich with product details
        rec_df = pd.DataFrame(recommendations)
        if len(rec_df) > 0:
            rec_df = rec_df.merge(
                self.products_df,
                on='product_id',
                how='left'
            )
        
        return rec_df
    
    def get_recommendations(self, user_id, n_recommendations=5, method='hybrid'):
        """
        Get recommendations for a user
        
        Args:
            user_id: User ID
            n_recommendations: Number of recommendations
            method: 'hybrid', 'collaborative', or 'content_based'
            
        Returns:
            DataFrame with recommended products
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        if method == 'hybrid':
            recommendations = self.hybrid_model.recommend(
                user_id,
                self.interactions_df,
                n_recommendations
            )
        elif method == 'collaborative':
            recommendations = self.hybrid_model.cf_model.recommend(
                user_id,
                n_recommendations
            )
        elif method == 'content_based':
            user_products = self.interactions_df[
                self.interactions_df['user_id'] == user_id
            ]['product_id'].tolist()
            recommendations = self.hybrid_model.cb_model.recommend_for_user(
                user_products,
                n_recommendations
            )
        else:
            raise ValueError(f"Unknown method: {method}")
        
        # Enrich with product details
        rec_df = pd.DataFrame(recommendations)
        if len(rec_df) > 0:
            rec_df = rec_df.merge(
                self.products_df,
                on='product_id',
                how='left'
            )
        
        return rec_df
    
    def get_similar_products(self, product_id, n_recommendations=5):
        """Get products similar to a given product"""
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        recommendations = self.hybrid_model.cb_model.recommend(
            product_id,
            n_recommendations
        )
        
        rec_df = pd.DataFrame(recommendations)
        if len(rec_df) > 0:
            rec_df = rec_df.merge(
                self.products_df,
                on='product_id',
                how='left'
            )
        
        return rec_df


if __name__ == "__main__":
    # Example usage
    print("E-Commerce Recommendation System")
    print("=" * 50)
    
    # Initialize system
    rec_system = RecommendationSystem()
    
    # Load data
    rec_system.load_data(
        'data/products.csv',
        'data/interactions.csv'
    )
    
    # Train models
    rec_system.train()
    
    # Get recommendations
    print("\nGetting recommendations for user 1...")
    recommendations = rec_system.get_recommendations(user_id=1, n_recommendations=5)
    print(recommendations[['product_id', 'name', 'score', 'method']])
