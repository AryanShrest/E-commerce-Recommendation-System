"""
Test and Demo Script
Demonstrates all features of the recommendation system

Author: [Your Name]
Student ID: [Your ID]
"""

import sys
import pandas as pd
from recommendation_engine import RecommendationSystem
from evaluation import RecommendationEvaluator

def print_section(title):
    """Print formatted section header"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")

def demo_basic_recommendations():
    """Demo: Basic recommendation functionality"""
    print_section("DEMO 1: Basic Recommendations")
    
    # Initialize system
    print("1. Initializing Recommendation System...")
    rec_system = RecommendationSystem()
    
    # Load data
    print("2. Loading data...")
    rec_system.load_data('data/products.csv', 'data/interactions.csv')
    
    # Train models
    print("3. Training models...")
    rec_system.train()
    
    # Get recommendations for a user
    print("\n4. Getting recommendations for User ID: 1")
    print("-" * 80)
    
    recommendations = rec_system.get_recommendations(
        user_id=1,
        n_recommendations=5,
        method='hybrid'
    )
    
    print("\nTop 5 Recommendations:")
    print(recommendations[['product_id', 'name', 'category', 'price', 'score']].to_string(index=False))
    
    return rec_system

def demo_method_comparison(rec_system):
    """Demo: Compare different recommendation methods"""
    print_section("DEMO 2: Method Comparison")
    
    user_id = 5
    n_recs = 5
    
    methods = {
        'Collaborative Filtering': 'collaborative',
        'Content-Based Filtering': 'content_based',
        'Hybrid Method': 'hybrid'
    }
    
    for method_name, method_code in methods.items():
        print(f"\n{method_name}:")
        print("-" * 80)
        
        try:
            recommendations = rec_system.get_recommendations(
                user_id=user_id,
                n_recommendations=n_recs,
                method=method_code
            )
            
            if len(recommendations) > 0:
                print(recommendations[['name', 'category', 'score']].to_string(index=False))
            else:
                print("No recommendations available")
                
        except Exception as e:
            print(f"Error: {str(e)}")

def demo_similar_products(rec_system):
    """Demo: Find similar products"""
    print_section("DEMO 3: Similar Products")
    
    # Get a random product
    product = rec_system.products_df.sample(1).iloc[0]
    
    print(f"Original Product:")
    print(f"  ID: {product['product_id']}")
    print(f"  Name: {product['name']}")
    print(f"  Category: {product['category']}")
    print(f"  Brand: {product['brand']}")
    print(f"  Price: ${product['price']:.2f}")
    
    print(f"\nFinding similar products...")
    print("-" * 80)
    
    similar = rec_system.get_similar_products(
        product_id=product['product_id'],
        n_recommendations=5
    )
    
    print("\nTop 5 Similar Products:")
    print(similar[['name', 'category', 'brand', 'price', 'score']].to_string(index=False))

def demo_user_history(rec_system):
    """Demo: Show user interaction history"""
    print_section("DEMO 4: User Interaction History")
    
    user_id = 10
    
    print(f"User ID: {user_id}")
    print("-" * 80)
    
    # Get user's interactions
    user_interactions = rec_system.interactions_df[
        rec_system.interactions_df['user_id'] == user_id
    ].sort_values('timestamp', ascending=False)
    
    if len(user_interactions) > 0:
        print(f"\nTotal Interactions: {len(user_interactions)}")
        print(f"Purchases: {len(user_interactions[user_interactions['interaction_type'] == 'purchase'])}")
        print(f"Cart Additions: {len(user_interactions[user_interactions['interaction_type'] == 'cart'])}")
        print(f"Views: {len(user_interactions[user_interactions['interaction_type'] == 'view'])}")
        
        # Show recent interactions with product details
        print("\nRecent Interactions:")
        print("-" * 80)
        
        recent = user_interactions.head(10).merge(
            rec_system.products_df[['product_id', 'name', 'category', 'price']],
            on='product_id',
            how='left'
        )
        
        print(recent[['name', 'category', 'interaction_type', 'rating', 'timestamp']].to_string(index=False))
    else:
        print("No interaction history found for this user")

def demo_statistics(rec_system):
    """Demo: System statistics"""
    print_section("DEMO 5: System Statistics")
    
    products_df = rec_system.products_df
    interactions_df = rec_system.interactions_df
    
    print("Dataset Overview:")
    print("-" * 80)
    print(f"Total Products: {len(products_df)}")
    print(f"Total Users: {interactions_df['user_id'].nunique()}")
    print(f"Total Interactions: {len(interactions_df)}")
    
    print("\nProduct Statistics:")
    print("-" * 80)
    print(f"Categories: {products_df['category'].nunique()}")
    print(f"Brands: {products_df['brand'].nunique()}")
    print(f"Average Price: ${products_df['price'].mean():.2f}")
    print(f"Price Range: ${products_df['price'].min():.2f} - ${products_df['price'].max():.2f}")
    print(f"Average Rating: {products_df['rating'].mean():.2f}⭐")
    
    print("\nTop 5 Categories by Product Count:")
    print("-" * 80)
    category_counts = products_df['category'].value_counts().head(5)
    for category, count in category_counts.items():
        print(f"  {category}: {count} products")
    
    print("\nTop 5 Brands:")
    print("-" * 80)
    brand_counts = products_df['brand'].value_counts().head(5)
    for brand, count in brand_counts.items():
        print(f"  {brand}: {count} products")
    
    print("\nInteraction Statistics:")
    print("-" * 80)
    interaction_counts = interactions_df['interaction_type'].value_counts()
    for itype, count in interaction_counts.items():
        print(f"  {itype.capitalize()}: {count} ({count/len(interactions_df)*100:.1f}%)")

def demo_evaluation(rec_system):
    """Demo: Model evaluation"""
    print_section("DEMO 6: Model Evaluation")
    
    print("Running comprehensive evaluation...")
    print("(This may take a minute...)\n")
    
    evaluator = RecommendationEvaluator(rec_system)
    
    # Run evaluation
    results = evaluator.run_full_evaluation(test_size=0.2)
    
    print("\n✅ Evaluation complete!")
    print("Results saved to: evaluation_results.png")

def demo_recommendations_by_category(rec_system):
    """Demo: Recommendations for different categories"""
    print_section("DEMO 7: Category-based Analysis")
    
    categories = rec_system.products_df['category'].unique()[:3]
    
    for category in categories:
        print(f"\n{category} Products:")
        print("-" * 80)
        
        category_products = rec_system.products_df[
            rec_system.products_df['category'] == category
        ].nlargest(3, 'rating')
        
        print(category_products[['name', 'brand', 'price', 'rating']].to_string(index=False))

def demo_price_based_recommendations(rec_system):
    """Demo: Budget-based recommendations"""
    print_section("DEMO 8: Budget-Based Recommendations")
    
    budgets = [
        ("Budget-Friendly", 0, 100),
        ("Mid-Range", 100, 500),
        ("Premium", 500, 3000)
    ]
    
    for label, min_price, max_price in budgets:
        print(f"\n{label} Products (${min_price}-${max_price}):")
        print("-" * 80)
        
        budget_products = rec_system.products_df[
            (rec_system.products_df['price'] >= min_price) &
            (rec_system.products_df['price'] <= max_price)
        ].nlargest(5, 'rating')
        
        if len(budget_products) > 0:
            print(budget_products[['name', 'category', 'price', 'rating']].to_string(index=False))
        else:
            print("No products in this price range")

def run_all_demos():
    """Run all demonstration scripts"""
    try:
        print("\n")
        print("╔" + "=" * 78 + "╗")
        print("║" + " " * 15 + "E-COMMERCE RECOMMENDATION SYSTEM DEMO" + " " * 25 + "║")
        print("║" + " " * 20 + "ST5000CEM - Individual Project" + " " * 27 + "║")
        print("╚" + "=" * 78 + "╝")
        
        # Run demos
        rec_system = demo_basic_recommendations()
        demo_method_comparison(rec_system)
        demo_similar_products(rec_system)
        demo_user_history(rec_system)
        demo_statistics(rec_system)
        demo_recommendations_by_category(rec_system)
        demo_price_based_recommendations(rec_system)
        demo_evaluation(rec_system)
        
        print_section("DEMO COMPLETE")
        print("✅ All demonstrations completed successfully!")
        print("\nNext Steps:")
        print("  1. Run the GUI: python gui_app.py")
        print("  2. Check evaluation results: evaluation_results.png")
        print("  3. Review the code and documentation")
        print("  4. Experiment with different parameters\n")
        
    except Exception as e:
        print(f"\n❌ Error during demo: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    run_all_demos()
