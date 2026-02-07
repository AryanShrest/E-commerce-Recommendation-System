# 🚀 Setup and Installation Guide

## E-Commerce Product Recommendation System

This guide will help you set up and run the project successfully.

---

## 📋 Prerequisites

### Required Software

1. **Python 3.8 or higher**
   - Download from: https://www.python.org/downloads/
   - Verify installation: `python --version`

2. **pip (Python package manager)**
   - Usually comes with Python
   - Verify: `pip --version`

3. **Git** (for version control)
   - Download from: https://git-scm.com/
   - Verify: `git --version`

### Optional but Recommended

- **Virtual Environment** (to isolate dependencies)
- **VS Code or PyCharm** (for code editing)
- **GitHub Desktop** (for easier Git management)

---

## 🔧 Installation Steps

### Step 1: Clone or Download the Project

**Option A: Using Git**
```bash
git clone <your-repository-url>
cd ecommerce_recommendation_system
```

**Option B: Download ZIP**
- Download the ZIP file
- Extract to your preferred location
- Open terminal/command prompt in the extracted folder

### Step 2: Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- pandas (data manipulation)
- numpy (numerical computing)
- scikit-learn (machine learning)
- scipy (scientific computing)
- matplotlib (visualization)
- seaborn (statistical visualization)
- Pillow (image handling)

### Step 4: Generate Dataset

```bash
python data_generator.py
```

This creates:
- `data/products.csv` (500 products)
- `data/interactions.csv` (10,000 user interactions)
- `data/data_statistics.csv` (dataset summary)

---

## ▶️ Running the Project

### Option 1: GUI Application (Recommended)

```bash
python gui_app.py
```

**What you can do:**
1. Load and train the model
2. Get personalized recommendations
3. Find similar products
4. View system statistics
5. Interactive product exploration

### Option 2: Run Demo Script

```bash
python demo.py
```

This runs all demonstrations including:
- Basic recommendations
- Method comparison
- Similar products
- User history analysis
- System statistics
- Model evaluation

### Option 3: Command Line Usage

```python
# Open Python interpreter
python

# Run commands
from recommendation_engine import RecommendationSystem

rec_system = RecommendationSystem()
rec_system.load_data('data/products.csv', 'data/interactions.csv')
rec_system.train()

# Get recommendations
recs = rec_system.get_recommendations(user_id=1, n_recommendations=10)
print(recs)
```

### Option 4: Run Evaluation

```bash
python evaluation.py
```

This will:
- Train the model
- Run comprehensive evaluation
- Generate evaluation plots
- Save results to `evaluation_results.png`

---

## 🧪 Testing the Installation

Run this quick test to ensure everything works:

```bash
python -c "from recommendation_engine import RecommendationSystem; print('✅ Installation successful!')"
```

If you see "✅ Installation successful!", you're good to go!

---

## 🐛 Troubleshooting

### Issue: "Module not found" error

**Solution:**
```bash
pip install -r requirements.txt --upgrade
```

### Issue: "Permission denied" on Windows

**Solution:**
Run command prompt as Administrator

### Issue: tkinter not found (for GUI)

**Windows:**
- Reinstall Python with "tcl/tk and IDLE" option checked

**Mac:**
```bash
brew install python-tk
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-tk
```

### Issue: GUI window too large for screen

**Solution:**
Edit `gui_app.py`, line 22:
```python
self.root.geometry("1200x800")  # Reduce from 1400x900
```

### Issue: "File not found" error

**Solution:**
Make sure you're in the project directory:
```bash
cd ecommerce_recommendation_system
ls  # Should see: data/, *.py files, etc.
```

### Issue: Memory error with large dataset

**Solution:**
Edit `data_generator.py`, reduce dataset size:
```python
generator = ECommerceDataGenerator(
    n_products=250,      # Reduced from 500
    n_users=500,         # Reduced from 1000
    n_interactions=5000  # Reduced from 10000
)
```

---

## 📁 Project Structure Overview

```
ecommerce_recommendation_system/
│
├── data/                       # Generated datasets
│   ├── products.csv
│   ├── interactions.csv
│   └── data_statistics.csv
│
├── recommendation_engine.py    # Core algorithms
├── data_generator.py          # Dataset generation
├── evaluation.py              # Model evaluation
├── gui_app.py                 # GUI application
├── demo.py                    # Demonstration script
│
├── requirements.txt           # Dependencies
├── README.md                  # Main documentation
├── SETUP.md                   # This file
└── .gitignore                 # Git ignore rules
```

---

## 🎯 Quick Start Commands

**First Time Setup:**
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Generate data
python data_generator.py

# 3. Run GUI
python gui_app.py
```

**Every Time You Come Back:**
```bash
# Activate virtual environment (if using)
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Run GUI
python gui_app.py
```

---

## 🎓 For Your Viva/Presentation

### Prepare These:

1. **Have the GUI running**
   ```bash
   python gui_app.py
   ```

2. **Have evaluation results ready**
   ```bash
   python evaluation.py
   # This generates evaluation_results.png
   ```

3. **Know these key points:**
   - How collaborative filtering works
   - How content-based filtering works
   - Why hybrid approach is better
   - What metrics you used for evaluation
   - How you handled cold-start problem

4. **Be ready to demonstrate:**
   - Getting recommendations for different users
   - Finding similar products
   - Explaining why certain products are recommended
   - Showing evaluation metrics

---

## 📊 What to Include in Your Report

1. **Introduction**
   - Problem definition
   - Why recommendation systems matter
   - Your approach

2. **Literature Review**
   - Collaborative filtering research
   - Content-based filtering papers
   - Hybrid approaches
   - E-commerce applications

3. **Methodology**
   - Data collection approach
   - Preprocessing steps
   - Algorithm selection and justification
   - Implementation details

4. **Results**
   - Evaluation metrics (Precision@K, Recall@K, F1)
   - Method comparison
   - Coverage, diversity, novelty analysis
   - Screenshots from GUI

5. **Discussion**
   - What worked well
   - What could be improved
   - Real-world applicability
   - Future enhancements

6. **Conclusion**
   - Summary of achievements
   - Key findings
   - Lessons learned

---

## 🔗 Useful Resources

### Academic Papers
- Recommender Systems Handbook (Ricci et al.)
- Matrix Factorization Techniques (Koren et al.)
- Content-Based Recommendation Systems (Lops et al.)

### Online Resources
- Scikit-learn Documentation: https://scikit-learn.org/
- Pandas Documentation: https://pandas.pydata.org/
- Python Tutorial: https://docs.python.org/3/tutorial/

### APA 7th Referencing
- Purdue OWL: https://owl.purdue.edu/owl/research_and_citation/apa_style/
- Cite This For Me: https://www.citethisforme.com/

---

## 💡 Tips for Success

1. **Start Early**: Don't wait until the last week
2. **Test Often**: Run the code regularly to catch issues
3. **Document Everything**: Keep notes on your decisions
4. **Backup Your Work**: Use Git commits frequently
5. **Ask for Help**: Contact your module leader if stuck
6. **Practice Demo**: Run through your presentation multiple times

---

## ✅ Pre-Submission Checklist

- [ ] All dependencies installed
- [ ] Dataset generated and loaded
- [ ] GUI runs without errors
- [ ] Evaluation completed with results
- [ ] Code committed to GitHub
- [ ] README.md updated with your details
- [ ] Report written (4000 words)
- [ ] Video demonstration recorded (10 minutes)
- [ ] Viva preparation done

---

## 📞 Getting Help

If you encounter issues:

1. **Check error messages** carefully
2. **Google the error** - most are common
3. **Check StackOverflow** for solutions
4. **Contact module leader**: stw0023@softwarica.edu.np
5. **Ask classmates** (but don't copy code!)

---

**Good luck with your project! 🚀**

Last Updated: February 2026
