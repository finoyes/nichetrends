"""
Niche Price Trend Predictor
Predicts price/trend of niche items using Linear Regression

Usage:
    python price_predictor.py --data <path_to_csv>
"""

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import argparse
from datetime import datetime
import numpy as np


class PricePredictor:
    """Main class for price prediction using Linear Regression"""
    
    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
        self.model = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.predictions = None
        
    def load_data(self):
        """Load data from CSV file"""
        print(f"Loading data from {self.data_path}...")
        self.df = pd.read_csv(self.data_path)
        print(f"Data loaded successfully! Shape: {self.df.shape}")
        print(f"\nFirst few rows:\n{self.df.head()}")
        print(f"\nColumn names: {list(self.df.columns)}")
        return self.df
    
    def clean_data(self):
        """Remove null values and clean the dataset"""
        print("\n--- Data Cleaning ---")
        print(f"Initial shape: {self.df.shape}")
        print(f"Null values before cleaning:\n{self.df.isnull().sum()}")
        
        # Remove rows with null values
        self.df = self.df.dropna()
        
        print(f"Shape after cleaning: {self.df.shape}")
        print(f"Null values after cleaning:\n{self.df.isnull().sum()}")
        
    def feature_engineering(self, date_column='date', price_column='price'):
        """
        Convert dates to 'Days since start' for linear regression
        
        Args:
            date_column: Name of the date column in the dataset
            price_column: Name of the price column in the dataset
        """
        print("\n--- Feature Engineering ---")
        
        # Convert date column to datetime
        self.df[date_column] = pd.to_datetime(self.df[date_column])
        
        # Calculate days since the first date
        min_date = self.df[date_column].min()
        self.df['days_since_start'] = (self.df[date_column] - min_date).dt.days
        
        print(f"Date range: {min_date.date()} to {self.df[date_column].max().date()}")
        print(f"Total days: {self.df['days_since_start'].max()}")
        print(f"\nFeature statistics:\n{self.df[['days_since_start', price_column]].describe()}")
        
        # Sort by date for better visualization
        self.df = self.df.sort_values('days_since_start')
        
    def split_data(self, feature_column='days_since_start', target_column='price', test_size=0.2):
        """
        Split data into training and testing sets
        
        Args:
            feature_column: Column to use as feature (X)
            target_column: Column to use as target (y)
            test_size: Proportion of data to use for testing (default: 0.2 = 20%)
        """
        print("\n--- Data Splitting ---")
        
        X = self.df[[feature_column]].values
        y = self.df[target_column].values
        
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )
        
        print(f"Training set size: {len(self.X_train)} ({(1-test_size)*100:.0f}%)")
        print(f"Testing set size: {len(self.X_test)} ({test_size*100:.0f}%)")
        
    def train_model(self):
        """Train the Linear Regression model"""
        print("\n--- Model Training ---")
        
        self.model = LinearRegression()
        self.model.fit(self.X_train, self.y_train)
        
        print("Model trained successfully!")
        print(f"Coefficient (slope): {self.model.coef_[0]:.4f}")
        print(f"Intercept: {self.model.intercept_:.4f}")
        
    def predict(self):
        """Make predictions on the test set"""
        print("\n--- Making Predictions ---")
        
        self.predictions = self.model.predict(self.X_test)
        
        print(f"Predictions generated for {len(self.predictions)} test samples")
        
    def evaluate_model(self):
        """Evaluate model performance"""
        print("\n--- Model Evaluation ---")
        
        mse = mean_squared_error(self.y_test, self.predictions)
        rmse = np.sqrt(mse)
        r2 = r2_score(self.y_test, self.predictions)
        
        print(f"Mean Squared Error (MSE): {mse:.2f}")
        print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")
        print(f"R² Score: {r2:.4f}")
        
        # Calculate mean absolute percentage error
        mape = np.mean(np.abs((self.y_test - self.predictions) / self.y_test)) * 100
        print(f"Mean Absolute Percentage Error (MAPE): {mape:.2f}%")
        
        return mse, rmse, r2, mape
    
    def visualize(self, save_path='price_prediction.png'):
        """
        Create visualization of actual prices vs predictions
        
        Args:
            save_path: Path to save the plot image
        """
        print("\n--- Creating Visualization ---")
        
        plt.figure(figsize=(14, 6))
        
        # Plot 1: Scatter plot with regression line
        plt.subplot(1, 2, 1)
        
        # Plot all actual data points
        plt.scatter(self.df['days_since_start'], self.df['price'], 
                   alpha=0.5, label='All Data', color='lightblue', s=30)
        
        # Highlight test data
        plt.scatter(self.X_test, self.y_test, 
                   alpha=0.7, label='Test Data', color='blue', s=50)
        
        # Plot regression line
        X_line = np.linspace(self.df['days_since_start'].min(), 
                            self.df['days_since_start'].max(), 100).reshape(-1, 1)
        y_line = self.model.predict(X_line)
        plt.plot(X_line, y_line, color='red', linewidth=2, label='Regression Line')
        
        plt.xlabel('Days Since Start', fontsize=12)
        plt.ylabel('Price', fontsize=12)
        plt.title('Price Trend Prediction', fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # Plot 2: Actual vs Predicted
        plt.subplot(1, 2, 2)
        plt.scatter(self.y_test, self.predictions, alpha=0.6, color='green')
        
        # Perfect prediction line
        min_val = min(self.y_test.min(), self.predictions.min())
        max_val = max(self.y_test.max(), self.predictions.max())
        plt.plot([min_val, max_val], [min_val, max_val], 
                'r--', linewidth=2, label='Perfect Prediction')
        
        plt.xlabel('Actual Price', fontsize=12)
        plt.ylabel('Predicted Price', fontsize=12)
        plt.title('Actual vs Predicted Prices', fontsize=14, fontweight='bold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Visualization saved to: {save_path}")
        plt.show()
        
    def predict_future(self, days_ahead=30):
        """
        Predict prices for future dates
        
        Args:
            days_ahead: Number of days to predict into the future
        """
        print(f"\n--- Future Predictions (Next {days_ahead} days) ---")
        
        current_max_days = self.df['days_since_start'].max()
        future_days = np.array([[current_max_days + i] for i in range(1, days_ahead + 1)])
        future_predictions = self.model.predict(future_days)
        
        print(f"{'Days from Start':<20} {'Predicted Price':<20}")
        print("-" * 40)
        for days, price in zip(future_days, future_predictions):
            print(f"{days[0]:<20} ${price:<20.2f}")
            
        return future_predictions
    
    def run_pipeline(self, date_column='date', price_column='price'):
        """
        Run the complete prediction pipeline
        
        Args:
            date_column: Name of the date column in your CSV
            price_column: Name of the price column in your CSV
        """
        print("=" * 60)
        print("NICHE PRICE TREND PREDICTOR")
        print("=" * 60)
        
        # Phase 1: Data Acquisition
        self.load_data()
        
        # Phase 2: Feature Engineering
        self.clean_data()
        self.feature_engineering(date_column, price_column)
        self.split_data(target_column=price_column)
        
        # Phase 3: Modeling & Visualization
        self.train_model()
        self.predict()
        self.evaluate_model()
        self.visualize()
        
        # Bonus: Future predictions
        self.predict_future(days_ahead=30)
        
        print("\n" + "=" * 60)
        print("PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 60)


def main():
    """Main function to run the price predictor"""
    parser = argparse.ArgumentParser(description='Predict niche item prices using Linear Regression')
    parser.add_argument('--data', type=str, default='sample_price_data.csv',
                       help='Path to CSV file with price data')
    parser.add_argument('--date-col', type=str, default='date',
                       help='Name of the date column (default: date)')
    parser.add_argument('--price-col', type=str, default='price',
                       help='Name of the price column (default: price)')
    
    args = parser.parse_args()
    
    # Create predictor and run pipeline
    predictor = PricePredictor(args.data)
    predictor.run_pipeline(date_column=args.date_col, price_column=args.price_col)


if __name__ == "__main__":
    main()
