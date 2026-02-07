"""
E-Commerce Recommendation System - GUI Application
Modern graphical interface for the recommendation system

Author: [Your Name]
Student ID: [Your ID]
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import pandas as pd
from recommendation_engine import RecommendationSystem
from PIL import Image, ImageTk
import threading


class RecommendationGUI:
    """GUI Application for E-Commerce Recommendation System"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("E-Commerce Product Recommendation System")
        self.root.geometry("1400x900")
        self.root.configure(bg='#f5f5f5')
        
        # Initialize recommendation system
        self.rec_system = None
        self.is_trained = False
        
        # Color scheme
        self.colors = {
            'primary': '#2c3e50',
            'secondary': '#3498db',
            'success': '#27ae60',
            'danger': '#e74c3c',
            'warning': '#f39c12',
            'light': '#ecf0f1',
            'dark': '#34495e',
            'white': '#ffffff'
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface"""
        
        # Header
        header_frame = tk.Frame(self.root, bg=self.colors['primary'], height=80)
        header_frame.pack(fill='x', side='top')
        
        title_label = tk.Label(
            header_frame,
            text="🛍️ E-Commerce Recommendation System",
            font=('Arial', 24, 'bold'),
            bg=self.colors['primary'],
            fg=self.colors['white']
        )
        title_label.pack(pady=20)
        
        # Main container
        main_container = tk.Frame(self.root, bg='#f5f5f5')
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left panel - Controls
        left_panel = tk.Frame(main_container, bg=self.colors['white'], 
                             relief='raised', borderwidth=2)
        left_panel.pack(side='left', fill='y', padx=(0, 10))
        
        self.setup_control_panel(left_panel)
        
        # Right panel - Results
        right_panel = tk.Frame(main_container, bg=self.colors['white'],
                              relief='raised', borderwidth=2)
        right_panel.pack(side='right', fill='both', expand=True)
        
        self.setup_results_panel(right_panel)
        
        # Status bar
        self.status_bar = tk.Label(
            self.root,
            text="Ready",
            bg=self.colors['dark'],
            fg=self.colors['white'],
            anchor='w',
            padx=10
        )
        self.status_bar.pack(fill='x', side='bottom')
        
    def setup_control_panel(self, parent):
        """Setup control panel with buttons and options"""
        
        # Title
        control_title = tk.Label(
            parent,
            text="Control Panel",
            font=('Arial', 16, 'bold'),
            bg=self.colors['white'],
            fg=self.colors['primary']
        )
        control_title.pack(pady=15)
        
        # System Status
        status_frame = tk.LabelFrame(
            parent,
            text="System Status",
            font=('Arial', 12, 'bold'),
            bg=self.colors['white'],
            fg=self.colors['primary']
        )
        status_frame.pack(fill='x', padx=15, pady=10)
        
        self.status_label = tk.Label(
            status_frame,
            text="❌ Not Trained",
            font=('Arial', 11),
            bg=self.colors['white'],
            fg=self.colors['danger']
        )
        self.status_label.pack(pady=10)
        
        # Load & Train Button
        train_btn = tk.Button(
            parent,
            text="🚀 Load Data & Train Model",
            font=('Arial', 12, 'bold'),
            bg=self.colors['success'],
            fg=self.colors['white'],
            command=self.load_and_train,
            cursor='hand2',
            relief='raised',
            borderwidth=2
        )
        train_btn.pack(fill='x', padx=15, pady=10)
        
        # User Selection
        user_frame = tk.LabelFrame(
            parent,
            text="User Selection",
            font=('Arial', 12, 'bold'),
            bg=self.colors['white'],
            fg=self.colors['primary']
        )
        user_frame.pack(fill='x', padx=15, pady=10)
        
        tk.Label(
            user_frame,
            text="User ID:",
            font=('Arial', 11),
            bg=self.colors['white']
        ).pack(pady=(10, 5))
        
        self.user_id_var = tk.StringVar(value="1")
        user_entry = tk.Entry(
            user_frame,
            textvariable=self.user_id_var,
            font=('Arial', 11),
            justify='center'
        )
        user_entry.pack(padx=10, pady=(0, 10), fill='x')
        
        # Recommendation Method
        method_frame = tk.LabelFrame(
            parent,
            text="Recommendation Method",
            font=('Arial', 12, 'bold'),
            bg=self.colors['white'],
            fg=self.colors['primary']
        )
        method_frame.pack(fill='x', padx=15, pady=10)
        
        self.method_var = tk.StringVar(value="hybrid")
        
        methods = [
            ("Hybrid (Best)", "hybrid"),
            ("Collaborative Filtering", "collaborative"),
            ("Content-Based", "content_based")
        ]
        
        for text, value in methods:
            rb = tk.Radiobutton(
                method_frame,
                text=text,
                variable=self.method_var,
                value=value,
                font=('Arial', 10),
                bg=self.colors['white']
            )
            rb.pack(anchor='w', padx=15, pady=3)
        
        # Number of Recommendations
        num_frame = tk.LabelFrame(
            parent,
            text="Number of Recommendations",
            font=('Arial', 12, 'bold'),
            bg=self.colors['white'],
            fg=self.colors['primary']
        )
        num_frame.pack(fill='x', padx=15, pady=10)
        
        self.num_recs_var = tk.IntVar(value=10)
        num_scale = tk.Scale(
            num_frame,
            from_=1,
            to=20,
            orient='horizontal',
            variable=self.num_recs_var,
            font=('Arial', 10),
            bg=self.colors['white']
        )
        num_scale.pack(fill='x', padx=10, pady=10)
        
        # Get Recommendations Button
        rec_btn = tk.Button(
            parent,
            text="🎯 Get Recommendations",
            font=('Arial', 12, 'bold'),
            bg=self.colors['secondary'],
            fg=self.colors['white'],
            command=self.get_recommendations,
            cursor='hand2',
            relief='raised',
            borderwidth=2
        )
        rec_btn.pack(fill='x', padx=15, pady=10)
        
        # Similar Products
        similar_frame = tk.LabelFrame(
            parent,
            text="Find Similar Products",
            font=('Arial', 12, 'bold'),
            bg=self.colors['white'],
            fg=self.colors['primary']
        )
        similar_frame.pack(fill='x', padx=15, pady=10)
        
        tk.Label(
            similar_frame,
            text="Product ID:",
            font=('Arial', 11),
            bg=self.colors['white']
        ).pack(pady=(10, 5))
        
        self.product_id_var = tk.StringVar(value="1")
        product_entry = tk.Entry(
            similar_frame,
            textvariable=self.product_id_var,
            font=('Arial', 11),
            justify='center'
        )
        product_entry.pack(padx=10, pady=(0, 10), fill='x')
        
        similar_btn = tk.Button(
            similar_frame,
            text="🔍 Find Similar",
            font=('Arial', 11, 'bold'),
            bg=self.colors['warning'],
            fg=self.colors['white'],
            command=self.find_similar_products,
            cursor='hand2'
        )
        similar_btn.pack(fill='x', padx=10, pady=(0, 10))
        
        # View Statistics Button
        stats_btn = tk.Button(
            parent,
            text="📊 View Statistics",
            font=('Arial', 11, 'bold'),
            bg=self.colors['dark'],
            fg=self.colors['white'],
            command=self.show_statistics,
            cursor='hand2'
        )
        stats_btn.pack(fill='x', padx=15, pady=10)
        
    def setup_results_panel(self, parent):
        """Setup results display panel"""
        
        # Title
        results_title = tk.Label(
            parent,
            text="Recommendations",
            font=('Arial', 16, 'bold'),
            bg=self.colors['white'],
            fg=self.colors['primary']
        )
        results_title.pack(pady=15)
        
        # Create Treeview for results
        tree_frame = tk.Frame(parent, bg=self.colors['white'])
        tree_frame.pack(fill='both', expand=True, padx=15, pady=10)
        
        # Scrollbars
        y_scrollbar = ttk.Scrollbar(tree_frame)
        y_scrollbar.pack(side='right', fill='y')
        
        x_scrollbar = ttk.Scrollbar(tree_frame, orient='horizontal')
        x_scrollbar.pack(side='bottom', fill='x')
        
        # Treeview
        self.results_tree = ttk.Treeview(
            tree_frame,
            columns=('ID', 'Name', 'Category', 'Brand', 'Price', 'Rating', 'Score', 'Method'),
            show='headings',
            yscrollcommand=y_scrollbar.set,
            xscrollcommand=x_scrollbar.set,
            height=20
        )
        
        # Configure scrollbars
        y_scrollbar.config(command=self.results_tree.yview)
        x_scrollbar.config(command=self.results_tree.xview)
        
        # Column headings
        headings = {
            'ID': 60,
            'Name': 250,
            'Category': 120,
            'Brand': 100,
            'Price': 80,
            'Rating': 60,
            'Score': 80,
            'Method': 150
        }
        
        for col, width in headings.items():
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=width, anchor='center')
        
        self.results_tree.pack(fill='both', expand=True)
        
        # Style for Treeview
        style = ttk.Style()
        style.configure(
            'Treeview',
            font=('Arial', 10),
            rowheight=30
        )
        style.configure(
            'Treeview.Heading',
            font=('Arial', 11, 'bold')
        )
        
        # Details panel
        details_frame = tk.LabelFrame(
            parent,
            text="Product Details",
            font=('Arial', 12, 'bold'),
            bg=self.colors['white'],
            fg=self.colors['primary']
        )
        details_frame.pack(fill='x', padx=15, pady=10)
        
        self.details_text = scrolledtext.ScrolledText(
            details_frame,
            height=8,
            font=('Arial', 10),
            wrap='word',
            bg='#f9f9f9'
        )
        self.details_text.pack(fill='x', padx=10, pady=10)
        
        # Bind selection event
        self.results_tree.bind('<<TreeviewSelect>>', self.on_product_select)
        
    def load_and_train(self):
        """Load data and train the recommendation system"""
        self.update_status("Loading data...", 'warning')
        
        def train_thread():
            try:
                self.rec_system = RecommendationSystem()
                self.rec_system.load_data(
                    'data/products.csv',
                    'data/interactions.csv'
                )
                self.rec_system.train()
                self.is_trained = True
                
                self.root.after(0, lambda: self.update_status(
                    "✅ System Trained Successfully!",
                    'success'
                ))
                self.root.after(0, lambda: self.status_label.config(
                    text="✅ Model Trained",
                    fg=self.colors['success']
                ))
                self.root.after(0, lambda: messagebox.showinfo(
                    "Success",
                    "Model trained successfully!\nReady to make recommendations."
                ))
                
            except Exception as e:
                self.root.after(0, lambda: self.update_status(
                    f"❌ Error: {str(e)}",
                    'danger'
                ))
                self.root.after(0, lambda: messagebox.showerror(
                    "Error",
                    f"Failed to train model:\n{str(e)}"
                ))
        
        thread = threading.Thread(target=train_thread)
        thread.daemon = True
        thread.start()
        
    def get_recommendations(self):
        """Get recommendations for a user"""
        if not self.is_trained:
            messagebox.showwarning(
                "Warning",
                "Please train the model first!"
            )
            return
        
        try:
            user_id = int(self.user_id_var.get())
            method = self.method_var.get()
            n_recs = self.num_recs_var.get()
            
            self.update_status(f"Getting recommendations for user {user_id}...", 'warning')
            
            recommendations = self.rec_system.get_recommendations(
                user_id=user_id,
                n_recommendations=n_recs,
                method=method
            )
            
            self.display_results(recommendations)
            self.update_status(f"✅ Found {len(recommendations)} recommendations", 'success')
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid user ID (number)")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to get recommendations:\n{str(e)}")
            self.update_status(f"❌ Error: {str(e)}", 'danger')
    
    def find_similar_products(self):
        """Find similar products"""
        if not self.is_trained:
            messagebox.showwarning("Warning", "Please train the model first!")
            return
        
        try:
            product_id = int(self.product_id_var.get())
            n_recs = self.num_recs_var.get()
            
            self.update_status(f"Finding similar products to {product_id}...", 'warning')
            
            similar_products = self.rec_system.get_similar_products(
                product_id=product_id,
                n_recommendations=n_recs
            )
            
            self.display_results(similar_products)
            self.update_status(
                f"✅ Found {len(similar_products)} similar products",
                'success'
            )
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid product ID (number)")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to find similar products:\n{str(e)}")
            self.update_status(f"❌ Error: {str(e)}", 'danger')
    
    def display_results(self, recommendations):
        """Display recommendations in the treeview"""
        # Clear existing items
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        if len(recommendations) == 0:
            messagebox.showinfo("Info", "No recommendations found")
            return
        
        # Add new items
        for _, row in recommendations.iterrows():
            values = (
                row.get('product_id', 'N/A'),
                row.get('name', 'N/A'),
                row.get('category', 'N/A'),
                row.get('brand', 'N/A'),
                f"${row.get('price', 0):.2f}",
                f"{row.get('rating', 0):.1f}⭐",
                f"{row.get('score', 0):.3f}",
                row.get('method', 'N/A')
            )
            self.results_tree.insert('', 'end', values=values)
    
    def on_product_select(self, event):
        """Handle product selection in treeview"""
        selection = self.results_tree.selection()
        if not selection:
            return
        
        item = self.results_tree.item(selection[0])
        values = item['values']
        
        # Get full product details
        product_id = values[0]
        product = self.rec_system.products_df[
            self.rec_system.products_df['product_id'] == product_id
        ]
        
        if len(product) > 0:
            product = product.iloc[0]
            details = f"""
Product ID: {product['product_id']}
Name: {product['name']}
Category: {product['category']} > {product.get('subcategory', 'N/A')}
Brand: {product['brand']}
Price: ${product['price']:.2f}
Rating: {product['rating']}⭐
Stock: {product.get('stock', 'N/A')} units

Description:
{product.get('description', 'No description available')}
            """
            
            self.details_text.delete('1.0', 'end')
            self.details_text.insert('1.0', details.strip())
    
    def show_statistics(self):
        """Show system statistics"""
        if not self.is_trained:
            messagebox.showwarning("Warning", "Please train the model first!")
            return
        
        stats_window = tk.Toplevel(self.root)
        stats_window.title("System Statistics")
        stats_window.geometry("600x500")
        stats_window.configure(bg=self.colors['white'])
        
        # Title
        title = tk.Label(
            stats_window,
            text="📊 System Statistics",
            font=('Arial', 18, 'bold'),
            bg=self.colors['white'],
            fg=self.colors['primary']
        )
        title.pack(pady=20)
        
        # Statistics
        products_df = self.rec_system.products_df
        interactions_df = self.rec_system.interactions_df
        
        stats = f"""
Total Products: {len(products_df)}
Total Users: {interactions_df['user_id'].nunique()}
Total Interactions: {len(interactions_df)}

Product Categories: {products_df['category'].nunique()}
Product Brands: {products_df['brand'].nunique()}

Average Product Price: ${products_df['price'].mean():.2f}
Price Range: ${products_df['price'].min():.2f} - ${products_df['price'].max():.2f}

Average Product Rating: {products_df['rating'].mean():.2f}⭐

Interactions by Type:
- Views: {len(interactions_df[interactions_df['interaction_type'] == 'view'])}
- Cart Additions: {len(interactions_df[interactions_df['interaction_type'] == 'cart'])}
- Purchases: {len(interactions_df[interactions_df['interaction_type'] == 'purchase'])}

Most Popular Category: {products_df['category'].mode()[0] if len(products_df) > 0 else 'N/A'}
Most Popular Brand: {products_df['brand'].mode()[0] if len(products_df) > 0 else 'N/A'}

Date Range: {interactions_df['timestamp'].min().date()} to {interactions_df['timestamp'].max().date()}
        """
        
        stats_text = scrolledtext.ScrolledText(
            stats_window,
            font=('Courier', 11),
            wrap='word',
            bg='#f9f9f9'
        )
        stats_text.pack(fill='both', expand=True, padx=20, pady=10)
        stats_text.insert('1.0', stats.strip())
        stats_text.configure(state='disabled')
        
        close_btn = tk.Button(
            stats_window,
            text="Close",
            font=('Arial', 12, 'bold'),
            bg=self.colors['danger'],
            fg=self.colors['white'],
            command=stats_window.destroy,
            cursor='hand2'
        )
        close_btn.pack(pady=20)
    
    def update_status(self, message, status_type='info'):
        """Update status bar"""
        colors = {
            'info': self.colors['dark'],
            'success': self.colors['success'],
            'warning': self.colors['warning'],
            'danger': self.colors['danger']
        }
        
        self.status_bar.config(
            text=message,
            bg=colors.get(status_type, self.colors['dark'])
        )


def main():
    """Main function to run the GUI"""
    root = tk.Tk()
    app = RecommendationGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
