"""
E-Commerce Recommendation System - Streamlit App
"""

import streamlit as st
import pandas as pd
from recommendation_engine import RecommendationSystem

# Page config
st.set_page_config(
    page_title="E-Commerce Recommendations",
    page_icon="🛍️",
    layout="wide"
)

# Initialize session state
if 'rec_system' not in st.session_state:
    st.session_state.rec_system = None
    st.session_state.is_trained = False

# Header
st.title("🛍️ E-Commerce Product Recommendation System")
st.markdown("---")

# Sidebar - Training
with st.sidebar:
    st.header("⚙️ System Setup")
    
    if st.button("🚀 Load & Train Model", type="primary"):
        with st.spinner("Training model..."):
            try:
                rec_system = RecommendationSystem()
                rec_system.load_data('data/products.csv', 'data/interactions.csv')
                rec_system.train()
                st.session_state.rec_system = rec_system
                st.session_state.is_trained = True
                st.success("✅ Model trained successfully!")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    st.markdown("---")
    
    if st.session_state.is_trained:
        st.success("✅ System Ready")
        
        # Statistics
        if st.checkbox("📊 Show Statistics"):
            products_df = st.session_state.rec_system.products_df
            interactions_df = st.session_state.rec_system.interactions_df
            
            st.metric("Total Products", len(products_df))
            st.metric("Total Users", interactions_df['user_id'].nunique())
            st.metric("Total Interactions", len(interactions_df))
    else:
        st.warning("⚠️ Model not trained")

# Main content
if not st.session_state.is_trained:
    st.info("👈 Please train the model first using the sidebar")
else:
    # Input section
    st.header("🛒 What have you purchased?")
    
    products_df = st.session_state.rec_system.products_df
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        selected_products = st.multiselect(
            "Select Product(s)",
            options=products_df['name'].tolist(),
            help="Select one or more products you have purchased"
        )
    
    with col2:
        n_recommendations = st.number_input(
            "Number of recommendations",
            min_value=1,
            max_value=20,
            value=10
        )
    
    if st.button("🎯 Get Similar Recommendations", type="primary"):
        if not selected_products:
            st.warning("⚠️ Please select at least one product")
        else:
            try:
                # Get product IDs from names
                product_ids = products_df[
                    products_df['name'].isin(selected_products)
                ]['product_id'].tolist()
                
                with st.spinner("Finding similar products..."):
                    recommendations = st.session_state.rec_system.get_recommendations_from_products(
                        product_ids=product_ids,
                        n_recommendations=n_recommendations
                    )
                
                if len(recommendations) > 0:
                    st.success(f"✅ Found {len(recommendations)} recommendations")
                    
                    # Display recommendations
                    st.markdown("---")
                    st.subheader("📦 Recommended Products")
                    
                    # Show as table
                    display_df = recommendations[[
                        'product_id', 'name', 'category', 'brand', 
                        'price', 'rating', 'score'
                    ]].copy()
                    
                    display_df['price'] = display_df['price'].apply(lambda x: f"${x:.2f}")
                    display_df['rating'] = display_df['rating'].apply(lambda x: f"{x:.1f}⭐")
                    display_df['score'] = display_df['score'].apply(lambda x: f"{x:.3f}")
                    
                    st.dataframe(display_df, use_container_width=True, hide_index=True)
                    
                    # Product details
                    st.markdown("---")
                    st.subheader("🔍 Product Details")
                    
                    selected_product = st.selectbox(
                        "Select a product to view details",
                        options=recommendations['product_id'].tolist(),
                        format_func=lambda x: recommendations[
                            recommendations['product_id'] == x
                        ]['name'].values[0]
                    )
                    
                    if selected_product:
                        product = recommendations[
                            recommendations['product_id'] == selected_product
                        ].iloc[0]
                        
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Price", f"${product['price']:.2f}")
                        with col2:
                            st.metric("Rating", f"{product['rating']:.1f}⭐")
                        with col3:
                            st.metric("Similarity Score", f"{product['score']:.3f}")
                        
                        st.write(f"**Category:** {product['category']}")
                        st.write(f"**Brand:** {product['brand']}")
                        st.write(f"**Description:** {product.get('description', 'N/A')}")
                else:
                    st.warning("No recommendations found")
                    
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
