"""
Model Evaluation Module
Evaluates recommendation system performance using multiple metrics

Author: [Your Name]
Student ID: [Your ID]
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime


class RecommendationEvaluator:
    """Evaluate recommendation system performance"""
    
    def __init__(self, rec_system):
        """
        Initialize evaluator
        
        Args:
            rec_system: Trained RecommendationSystem instance
        """
        self.rec_system = rec_system
        self.results = {}
        
    def split_data(self, interactions_df, test_size=0.2, random_state=42):
        """
        Split interaction data into train and test sets
        
        Args:
            interactions_df: Full interaction dataset
            test_size: Proportion of data for testing
            random_state: Random seed
            
        Returns:
            train_df, test_df
        """
        # Only use interactions with ratings (purchases)
        rated_interactions = interactions_df[
            interactions_df['rating'] > 0
        ].copy()
        
        # Split by timestamp to simulate real-world scenario
        train_df, test_df = train_test_split(
            rated_interactions,
            test_size=test_size,
            random_state=random_state
        )
        
        print(f"✓ Data split: {len(train_df)} train, {len(test_df)} test")
        return train_df, test_df
    
    def evaluate_precision_recall_at_k(self, test_df, k_values=[5, 10, 20]):
        """
        Calculate Precision@K and Recall@K
        
        Args:
            test_df: Test interaction data
            k_values: List of K values to evaluate
            
        Returns:
            Dictionary with precision and recall scores
        """
        print("\nEvaluating Precision@K and Recall@K...")
        
        results = {k: {'precision': [], 'recall': []} for k in k_values}
        
        # Get unique users in test set
        test_users = test_df['user_id'].unique()
        
        for user_id in test_users:
            # Get actual items user interacted with
            actual_items = set(
                test_df[test_df['user_id'] == user_id]['product_id'].values
            )
            
            if len(actual_items) == 0:
                continue
            
            try:
                # Get recommendations for each K
                for k in k_values:
                    recommendations = self.rec_system.get_recommendations(
                        user_id,
                        n_recommendations=k,
                        method='hybrid'
                    )
                    
                    if len(recommendations) == 0:
                        continue
                    
                    recommended_items = set(recommendations['product_id'].values)
                    
                    # Calculate hits
                    hits = len(actual_items & recommended_items)
                    
                    # Precision@K
                    precision = hits / k if k > 0 else 0
                    results[k]['precision'].append(precision)
                    
                    # Recall@K
                    recall = hits / len(actual_items) if len(actual_items) > 0 else 0
                    results[k]['recall'].append(recall)
                    
            except Exception as e:
                continue
        
        # Calculate average metrics
        avg_results = {}
        for k in k_values:
            avg_results[k] = {
                'precision': np.mean(results[k]['precision']) if results[k]['precision'] else 0,
                'recall': np.mean(results[k]['recall']) if results[k]['recall'] else 0,
                'f1': 0
            }
            
            # Calculate F1 score
            p = avg_results[k]['precision']
            r = avg_results[k]['recall']
            avg_results[k]['f1'] = 2 * (p * r) / (p + r) if (p + r) > 0 else 0
        
        self.results['precision_recall'] = avg_results
        
        # Print results
        print("\nPrecision@K, Recall@K, and F1@K:")
        print("-" * 60)
        for k, metrics in avg_results.items():
            print(f"K={k:2d} | Precision: {metrics['precision']:.4f} | "
                  f"Recall: {metrics['recall']:.4f} | F1: {metrics['f1']:.4f}")
        
        return avg_results
    
    def evaluate_coverage(self, test_df, n_recommendations=10):
        """
        Calculate catalog coverage
        
        Args:
            test_df: Test data
            n_recommendations: Number of recommendations per user
            
        Returns:
            Coverage percentage
        """
        print("\nEvaluating catalog coverage...")
        
        test_users = test_df['user_id'].unique()
        all_products = set(self.rec_system.products_df['product_id'].values)
        recommended_products = set()
        
        for user_id in test_users[:100]:  # Sample 100 users for efficiency
            try:
                recommendations = self.rec_system.get_recommendations(
                    user_id,
                    n_recommendations=n_recommendations,
                    method='hybrid'
                )
                if len(recommendations) > 0:
                    recommended_products.update(recommendations['product_id'].values)
            except:
                continue
        
        coverage = len(recommended_products) / len(all_products) * 100
        self.results['coverage'] = coverage
        
        print(f"✓ Catalog Coverage: {coverage:.2f}%")
        print(f"  Unique products recommended: {len(recommended_products)}/{len(all_products)}")
        
        return coverage
    
    def evaluate_diversity(self, test_df, n_recommendations=10):
        """
        Calculate recommendation diversity (inter-list diversity)
        
        Args:
            test_df: Test data
            n_recommendations: Number of recommendations
            
        Returns:
            Average diversity score
        """
        print("\nEvaluating recommendation diversity...")
        
        test_users = test_df['user_id'].unique()[:100]  # Sample users
        all_recommendations = []
        
        for user_id in test_users:
            try:
                recommendations = self.rec_system.get_recommendations(
                    user_id,
                    n_recommendations=n_recommendations,
                    method='hybrid'
                )
                if len(recommendations) > 0:
                    all_recommendations.append(
                        set(recommendations['product_id'].values)
                    )
            except:
                continue
        
        # Calculate pairwise Jaccard distance
        diversities = []
        for i in range(len(all_recommendations)):
            for j in range(i + 1, len(all_recommendations)):
                intersection = len(
                    all_recommendations[i] & all_recommendations[j]
                )
                union = len(all_recommendations[i] | all_recommendations[j])
                
                if union > 0:
                    # Jaccard distance (1 - Jaccard similarity)
                    diversity = 1 - (intersection / union)
                    diversities.append(diversity)
        
        avg_diversity = np.mean(diversities) if diversities else 0
        self.results['diversity'] = avg_diversity
        
        print(f"✓ Average Diversity: {avg_diversity:.4f}")
        print(f"  (0 = identical recommendations, 1 = completely different)")
        
        return avg_diversity
    
    def evaluate_novelty(self, test_df, n_recommendations=10):
        """
        Calculate recommendation novelty (recommending less popular items)
        
        Args:
            test_df: Test data
            n_recommendations: Number of recommendations
            
        Returns:
            Average novelty score
        """
        print("\nEvaluating recommendation novelty...")
        
        # Calculate product popularity
        product_popularity = self.rec_system.interactions_df[
            'product_id'
        ].value_counts()
        total_interactions = len(self.rec_system.interactions_df)
        
        test_users = test_df['user_id'].unique()[:100]
        novelty_scores = []
        
        for user_id in test_users:
            try:
                recommendations = self.rec_system.get_recommendations(
                    user_id,
                    n_recommendations=n_recommendations,
                    method='hybrid'
                )
                
                if len(recommendations) > 0:
                    # Calculate average popularity of recommendations
                    rec_products = recommendations['product_id'].values
                    popularities = [
                        product_popularity.get(pid, 0) / total_interactions
                        for pid in rec_products
                    ]
                    
                    # Novelty = 1 - average popularity
                    novelty = 1 - np.mean(popularities)
                    novelty_scores.append(novelty)
                    
            except:
                continue
        
        avg_novelty = np.mean(novelty_scores) if novelty_scores else 0
        self.results['novelty'] = avg_novelty
        
        print(f"✓ Average Novelty: {avg_novelty:.4f}")
        print(f"  (0 = only popular items, 1 = only unpopular items)")
        
        return avg_novelty
    
    def compare_methods(self, test_df, methods=['collaborative', 'content_based', 'hybrid']):
        """
        Compare different recommendation methods
        
        Args:
            test_df: Test data
            methods: List of methods to compare
            
        Returns:
            Comparison results
        """
        print("\nComparing recommendation methods...")
        
        comparison = {method: {'precision': [], 'recall': []} 
                     for method in methods}
        
        test_users = test_df['user_id'].unique()[:50]  # Sample for efficiency
        k = 10
        
        for user_id in test_users:
            actual_items = set(
                test_df[test_df['user_id'] == user_id]['product_id'].values
            )
            
            if len(actual_items) == 0:
                continue
            
            for method in methods:
                try:
                    recommendations = self.rec_system.get_recommendations(
                        user_id,
                        n_recommendations=k,
                        method=method
                    )
                    
                    if len(recommendations) > 0:
                        recommended_items = set(
                            recommendations['product_id'].values
                        )
                        hits = len(actual_items & recommended_items)
                        
                        precision = hits / k if k > 0 else 0
                        recall = hits / len(actual_items) if len(actual_items) > 0 else 0
                        
                        comparison[method]['precision'].append(precision)
                        comparison[method]['recall'].append(recall)
                except:
                    continue
        
        # Calculate averages
        results = {}
        for method in methods:
            results[method] = {
                'precision': np.mean(comparison[method]['precision']) 
                            if comparison[method]['precision'] else 0,
                'recall': np.mean(comparison[method]['recall']) 
                         if comparison[method]['recall'] else 0
            }
            results[method]['f1'] = (
                2 * results[method]['precision'] * results[method]['recall'] /
                (results[method]['precision'] + results[method]['recall'])
                if (results[method]['precision'] + results[method]['recall']) > 0 else 0
            )
        
        self.results['method_comparison'] = results
        
        print("\nMethod Comparison (Precision, Recall, F1 @ K=10):")
        print("-" * 70)
        for method, metrics in results.items():
            print(f"{method:20s} | P: {metrics['precision']:.4f} | "
                  f"R: {metrics['recall']:.4f} | F1: {metrics['f1']:.4f}")
        
        return results
    
    def run_full_evaluation(self, test_size=0.2):
        """
        Run complete evaluation suite
        
        Args:
            test_size: Proportion of data for testing
            
        Returns:
            Complete evaluation results
        """
        print("\n" + "=" * 70)
        print("RUNNING FULL EVALUATION")
        print("=" * 70)
        
        # Split data
        train_df, test_df = self.split_data(
            self.rec_system.interactions_df,
            test_size=test_size
        )
        
        # Retrain on training data
        print("\nRetraining model on training data...")
        self.rec_system.interactions_df = train_df
        self.rec_system.train()
        
        # Run evaluations
        self.evaluate_precision_recall_at_k(test_df)
        self.evaluate_coverage(test_df)
        self.evaluate_diversity(test_df)
        self.evaluate_novelty(test_df)
        self.compare_methods(test_df)
        
        # Generate visualizations
        self.visualize_results()
        
        print("\n" + "=" * 70)
        print("EVALUATION COMPLETE")
        print("=" * 70)
        
        return self.results
    
    def visualize_results(self):
        """Generate visualization plots"""
        print("\nGenerating visualization plots...")
        
        # Create figure with subplots
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Recommendation System Evaluation Results', 
                     fontsize=16, fontweight='bold')
        
        # Plot 1: Precision, Recall, F1 @ K
        if 'precision_recall' in self.results:
            ax = axes[0, 0]
            pr_data = self.results['precision_recall']
            k_values = list(pr_data.keys())
            
            precisions = [pr_data[k]['precision'] for k in k_values]
            recalls = [pr_data[k]['recall'] for k in k_values]
            f1s = [pr_data[k]['f1'] for k in k_values]
            
            x = np.arange(len(k_values))
            width = 0.25
            
            ax.bar(x - width, precisions, width, label='Precision', alpha=0.8)
            ax.bar(x, recalls, width, label='Recall', alpha=0.8)
            ax.bar(x + width, f1s, width, label='F1 Score', alpha=0.8)
            
            ax.set_xlabel('K Value')
            ax.set_ylabel('Score')
            ax.set_title('Precision, Recall, and F1 Score @ K')
            ax.set_xticks(x)
            ax.set_xticklabels([f'K={k}' for k in k_values])
            ax.legend()
            ax.grid(True, alpha=0.3)
        
        # Plot 2: Method Comparison
        if 'method_comparison' in self.results:
            ax = axes[0, 1]
            mc_data = self.results['method_comparison']
            methods = list(mc_data.keys())
            
            precisions = [mc_data[m]['precision'] for m in methods]
            recalls = [mc_data[m]['recall'] for m in methods]
            f1s = [mc_data[m]['f1'] for m in methods]
            
            x = np.arange(len(methods))
            width = 0.25
            
            ax.bar(x - width, precisions, width, label='Precision', alpha=0.8)
            ax.bar(x, recalls, width, label='Recall', alpha=0.8)
            ax.bar(x + width, f1s, width, label='F1 Score', alpha=0.8)
            
            ax.set_xlabel('Method')
            ax.set_ylabel('Score')
            ax.set_title('Method Comparison (K=10)')
            ax.set_xticks(x)
            ax.set_xticklabels(methods, rotation=15, ha='right')
            ax.legend()
            ax.grid(True, alpha=0.3)
        
        # Plot 3: Coverage, Diversity, Novelty
        ax = axes[1, 0]
        metrics = ['Coverage (%)', 'Diversity', 'Novelty']
        values = [
            self.results.get('coverage', 0),
            self.results.get('diversity', 0) * 100,  # Scale to percentage
            self.results.get('novelty', 0) * 100     # Scale to percentage
        ]
        colors = ['#2ecc71', '#3498db', '#e74c3c']
        
        bars = ax.bar(metrics, values, color=colors, alpha=0.8)
        ax.set_ylabel('Score')
        ax.set_title('System Characteristics')
        ax.grid(True, alpha=0.3, axis='y')
        
        # Add value labels on bars
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{value:.2f}',
                   ha='center', va='bottom', fontweight='bold')
        
        # Plot 4: Summary Table
        ax = axes[1, 1]
        ax.axis('off')
        
        summary_data = []
        if 'precision_recall' in self.results:
            pr = self.results['precision_recall'][10]  # Use K=10
            summary_data.extend([
                ['Precision@10', f"{pr['precision']:.4f}"],
                ['Recall@10', f"{pr['recall']:.4f}"],
                ['F1@10', f"{pr['f1']:.4f}"]
            ])
        
        summary_data.extend([
            ['Coverage', f"{self.results.get('coverage', 0):.2f}%"],
            ['Diversity', f"{self.results.get('diversity', 0):.4f}"],
            ['Novelty', f"{self.results.get('novelty', 0):.4f}"]
        ])
        
        if 'method_comparison' in self.results:
            best_method = max(
                self.results['method_comparison'].items(),
                key=lambda x: x[1]['f1']
            )
            summary_data.append(['Best Method', best_method[0].title()])
        
        table = ax.table(cellText=summary_data,
                        colLabels=['Metric', 'Value'],
                        cellLoc='left',
                        loc='center',
                        colWidths=[0.6, 0.4])
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        table.scale(1, 2)
        
        # Style the header
        for i in range(2):
            table[(0, i)].set_facecolor('#3498db')
            table[(0, i)].set_text_props(weight='bold', color='white')
        
        ax.set_title('Evaluation Summary', fontweight='bold', pad=20)
        
        plt.tight_layout()
        plt.savefig('evaluation_results.png', dpi=300, bbox_inches='tight')
        print("✓ Saved evaluation_results.png")
        
        return fig


if __name__ == "__main__":
    from recommendation_engine import RecommendationSystem
    
    print("Recommendation System Evaluator")
    print("=" * 50)
    
    # Load and train system
    rec_system = RecommendationSystem()
    rec_system.load_data('data/products.csv', 'data/interactions.csv')
    rec_system.train()
    
    # Run evaluation
    evaluator = RecommendationEvaluator(rec_system)
    results = evaluator.run_full_evaluation(test_size=0.2)
