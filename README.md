# 🛍️ E-Commerce Product Recommendation System

## ST5000CEM - Introduction to Artificial Intelligence
**Coursework: Individual Project**

---

## 📋 Project Overview

This project implements a comprehensive **E-Commerce Product Recommendation System** using multiple AI algorithms. The system provides personalized product recommendations by combining **Collaborative Filtering** and **Content-Based Filtering** approaches through a sophisticated hybrid model.

### Key Features

- ✅ **Multiple Recommendation Algorithms**:
  - Collaborative Filtering (User-based)
  - Content-Based Filtering (Product features)
  - Hybrid Approach (Combined method)

- ✅ **Advanced Features**:
  - Personalized user recommendations
  - Similar product discovery
  - Real-time product search
  - Comprehensive evaluation metrics

- ✅ **User Interfaces**:
  - Modern GUI application (Tkinter)
  - Command-line interface
  - Interactive visualizations

- ✅ **Robust Evaluation**:
  - Precision, Recall, F1-Score @ K
  - Catalog Coverage
  - Recommendation Diversity
  - Novelty Score
  - Method Comparison

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**:
```bash
git clone <your-repository-url>
cd ecommerce_recommendation_system
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Generate dataset** (if not already present):
```bash
python data_generator.py
```

4. **Run the GUI application**:
```bash
python gui_app.py
```

---

## 📁 Project Structure

```
ecommerce_recommendation_system/
│
├── data/                          # Dataset directory
│   ├── products.csv              # Product catalog
│   ├── interactions.csv          # User-product interactions
│   └── data_statistics.csv       # Dataset statistics
│
├── recommendation_engine.py       # Core recommendation algorithms
├── data_generator.py             # Synthetic data generation
├── evaluation.py                 # Model evaluation module
├── gui_app.py                    # GUI application
│
├── requirements.txt              # Python dependencies
├── README.md                     # This file
└── .gitignore                    # Git ignore rules
```

---

## 🎯 How to Use

### GUI Application

1. **Launch the GUI**:
```bash
python gui_app.py
```

2. **Load & Train Model**:
   - Click "🚀 Load Data & Train Model"
   - Wait for training to complete

3. **Get Recommendations**:
   - Enter a User ID (1-1000)
   - Select recommendation method
   - Choose number of recommendations
   - Click "🎯 Get Recommendations"

4. **Find Similar Products**:
   - Enter a Product ID
   - Click "🔍 Find Similar"

5. **View Statistics**:
   - Click "📊 View Statistics" for system overview

### Command Line Usage

```python
from recommendation_engine import RecommendationSystem

# Initialize system
rec_system = RecommendationSystem()

# Load data
rec_system.load_data('data/products.csv', 'data/interactions.csv')

# Train models
rec_system.train()

# Get recommendations for user
recommendations = rec_system.get_recommendations(
    user_id=1,
    n_recommendations=10,
    method='hybrid'
)

print(recommendations)
```

### Model Evaluation

```python
from evaluation import RecommendationEvaluator

# Create evaluator
evaluator = RecommendationEvaluator(rec_system)

# Run full evaluation
results = evaluator.run_full_evaluation(test_size=0.2)
```

---

## 🧠 Algorithm Details

### 1. Collaborative Filtering

Uses **K-Nearest Neighbors (KNN)** with cosine similarity to find users with similar preferences.

**Key Features**:
- User-item interaction matrix
- Sparse matrix optimization
- Cold-start handling with popular items

**Strengths**:
- Discovers hidden patterns
- No feature engineering needed
- Effective for users with interaction history

### 2. Content-Based Filtering

Uses **TF-IDF vectorization** and cosine similarity on product features.

**Key Features**:
- Text feature extraction (name, category, description)
- N-gram analysis (unigrams and bigrams)
- Feature importance weighting

**Strengths**:
- Works for new products
- Explainable recommendations
- No cold-start for products

### 3. Hybrid Model

Combines both approaches with weighted scoring.

**Key Features**:
- Configurable weights (default: 60% CF, 40% CB)
- Score normalization
- Best of both worlds

**Strengths**:
- Higher accuracy
- Robust performance
- Handles various scenarios

---

## 📊 Evaluation Metrics

### Ranking Metrics
- **Precision@K**: Accuracy of top-K recommendations
- **Recall@K**: Coverage of relevant items in top-K
- **F1-Score@K**: Harmonic mean of precision and recall

### System Characteristics
- **Coverage**: Percentage of catalog recommended
- **Diversity**: Variety in recommendations across users
- **Novelty**: Balance between popular and niche items

### Method Comparison
- Performance comparison across all three methods
- Statistical significance testing
- Visual result analysis

---

## 📈 Dataset Information

### Products Dataset
- **500 products** across 6 categories
- **Attributes**: ID, name, category, subcategory, brand, price, rating, stock, description
- **Categories**: Electronics, Fashion, Home & Kitchen, Beauty, Sports, Books

### Interactions Dataset
- **10,000 user interactions**
- **1,000 unique users**
- **Interaction types**: View, Add to Cart, Purchase
- **Time range**: Last 6 months
- **Ratings**: 1-5 stars for purchases

---

## 🎨 GUI Features

### Modern Interface
- Clean, professional design
- Color-coded status indicators
- Real-time updates

### Interactive Elements
- Product selection and details
- Multiple recommendation methods
- Adjustable parameters
- Statistics dashboard

### Responsive Design
- Scrollable result lists
- Resizable windows
- Keyboard shortcuts

---

## 🔧 Technical Implementation

### Technologies Used
- **Python 3.8+**: Core programming language
- **Pandas**: Data manipulation
- **NumPy**: Numerical computations
- **Scikit-learn**: ML algorithms and metrics
- **SciPy**: Sparse matrix operations
- **Matplotlib/Seaborn**: Visualizations
- **Tkinter**: GUI framework

### Design Patterns
- Object-Oriented Programming
- Modular architecture
- Separation of concerns
- Reusable components

### Performance Optimizations
- Sparse matrix usage for memory efficiency
- Batch processing for large datasets
- Caching for repeated queries
- Multi-threading for GUI responsiveness

---

## 📝 Future Enhancements

1. **Deep Learning Integration**:
   - Neural Collaborative Filtering
   - Recurrent Neural Networks for sequential patterns
   - Embedding layers for feature learning

2. **Advanced Features**:
   - Real-time recommendations
   - A/B testing framework
   - Contextual recommendations (time, location)
   - Multi-objective optimization

3. **Scalability**:
   - Distributed computing support
   - Database integration
   - API development
   - Cloud deployment

4. **User Experience**:
   - Web interface
   - Mobile app
   - Recommendation explanations
   - Feedback collection

---

## 🐛 Troubleshooting

### Common Issues

**Import Errors**:
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

**Data Not Found**:
```bash
# Regenerate dataset
python data_generator.py
```

**GUI Not Opening**:
- Ensure tkinter is installed: `python -m tkinter`
- Try running as administrator

**Memory Issues**:
- Reduce dataset size in data_generator.py
- Use sparse matrices (already implemented)

---

## 👥 Author

**[Your Name]**
- Student ID: [Your ID]
- Module: ST5000CEM - Introduction to Artificial Intelligence
- Institution: Softwarica College of IT & E-Commerce
- In collaboration with: Coventry University

---

## 📄 License

This project is created for academic purposes as part of the ST5000CEM coursework.

---

## 🙏 Acknowledgments

- Module Leader: Er. Suman Shrestha
- Softwarica College of IT & E-Commerce
- Coventry University
- Open-source community for excellent libraries

---

## 📞 Contact

For questions or feedback:
- Email: [Your Email]
- GitHub: [Your GitHub]

---

**Last Updated**: February 2026
