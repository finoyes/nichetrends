"""
Data Acquisition Helper Script
Provides functions to download/generate sample price data for various niche items

Supported Sources:
- Sample GPU prices
- Sample Retro Game prices
- Sample Stock data
- CSV file generator for custom data
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


class DataGenerator:
    """Generate sample price data for testing the predictor"""
    
    @staticmethod
    def generate_gpu_prices(days=365, save_path='gpu_prices.csv'):
        """
        Generate sample GPU price data with realistic trends
        
        Args:
            days: Number of days of data to generate
            save_path: Path to save the CSV file
        """
        print(f"Generating {days} days of GPU price data...")
        
        start_date = datetime.now() - timedelta(days=days)
        dates = [start_date + timedelta(days=i) for i in range(days)]
        
        # Base price with upward trend and some volatility
        base_price = 500
        trend = 0.5  # Price increases by $0.50 per day on average
        volatility = 30  # Random fluctuation
        
        prices = []
        for i in range(days):
            # Trend + random walk + seasonality
            seasonal = 20 * np.sin(2 * np.pi * i / 90)  # 90-day cycle
            price = base_price + (trend * i) + seasonal + random.gauss(0, volatility)
            prices.append(max(price, 100))  # Ensure price doesn't go below $100
        
        df = pd.DataFrame({
            'date': dates,
            'price': prices,
            'item': 'NVIDIA RTX 4070'
        })
        
        df.to_csv(save_path, index=False)
        print(f"GPU price data saved to: {save_path}")
        print(f"Price range: ${df['price'].min():.2f} - ${df['price'].max():.2f}")
        return df
    
    @staticmethod
    def generate_retro_game_prices(days=365, save_path='retro_game_prices.csv'):
        """
        Generate sample retro game price data
        
        Args:
            days: Number of days of data to generate
            save_path: Path to save the CSV file
        """
        print(f"Generating {days} days of retro game price data...")
        
        start_date = datetime.now() - timedelta(days=days)
        dates = [start_date + timedelta(days=i) for i in range(days)]
        
        # Retro games typically appreciate over time
        base_price = 50
        trend = 0.15  # Slower appreciation
        volatility = 5
        
        prices = []
        for i in range(days):
            # Exponential-like growth with noise
            growth_factor = 1 + (i / 1000)
            price = base_price * growth_factor + random.gauss(0, volatility)
            prices.append(max(price, 20))
        
        df = pd.DataFrame({
            'date': dates,
            'price': prices,
            'item': 'Pokemon Crystal (Sealed)'
        })
        
        df.to_csv(save_path, index=False)
        print(f"Retro game price data saved to: {save_path}")
        print(f"Price range: ${df['price'].min():.2f} - ${df['price'].max():.2f}")
        return df
    
    @staticmethod
    def generate_stock_prices(days=365, save_path='stock_prices.csv'):
        """
        Generate sample stock price data with realistic patterns
        
        Args:
            days: Number of days of data to generate
            save_path: Path to save the CSV file
        """
        print(f"Generating {days} days of stock price data...")
        
        start_date = datetime.now() - timedelta(days=days)
        dates = [start_date + timedelta(days=i) for i in range(days)]
        
        # Stock with general upward trend but high volatility
        base_price = 100
        trend = 0.1
        volatility = 3
        
        prices = [base_price]
        for i in range(1, days):
            # Random walk with drift
            change = trend + random.gauss(0, volatility)
            new_price = prices[-1] + change
            prices.append(max(new_price, 10))
        
        df = pd.DataFrame({
            'date': dates,
            'price': prices,
            'item': 'TECH Stock'
        })
        
        df.to_csv(save_path, index=False)
        print(f"Stock price data saved to: {save_path}")
        print(f"Price range: ${df['price'].min():.2f} - ${df['price'].max():.2f}")
        return df
    
    @staticmethod
    def generate_custom_data(
        days=365, 
        base_price=100, 
        trend=0.5, 
        volatility=10,
        item_name='Custom Item',
        save_path='custom_prices.csv'
    ):
        """
        Generate custom price data with specified parameters
        
        Args:
            days: Number of days of data
            base_price: Starting price
            trend: Daily price change (can be negative for declining prices)
            volatility: Random fluctuation amount
            item_name: Name of the item
            save_path: Path to save the CSV file
        """
        print(f"Generating {days} days of custom price data...")
        
        start_date = datetime.now() - timedelta(days=days)
        dates = [start_date + timedelta(days=i) for i in range(days)]
        
        prices = []
        for i in range(days):
            price = base_price + (trend * i) + random.gauss(0, volatility)
            prices.append(max(price, 1))  # Ensure positive price
        
        df = pd.DataFrame({
            'date': dates,
            'price': prices,
            'item': item_name
        })
        
        df.to_csv(save_path, index=False)
        print(f"Custom price data saved to: {save_path}")
        print(f"Price range: ${df['price'].min():.2f} - ${df['price'].max():.2f}")
        return df


def download_kaggle_dataset(dataset_name, save_path='kaggle_data.csv'):
    """
    Placeholder function for Kaggle dataset download
    
    To use Kaggle API:
    1. Install: pip install kaggle
    2. Setup API key: https://github.com/Kaggle/kaggle-api#api-credentials
    3. Use: kaggle datasets download -d <dataset-name>
    
    Args:
        dataset_name: Kaggle dataset identifier
        save_path: Where to save the downloaded file
    """
    print("=" * 60)
    print("KAGGLE DATASET DOWNLOAD")
    print("=" * 60)
    print("\nTo download Kaggle datasets, follow these steps:")
    print("\n1. Install Kaggle API:")
    print("   pip install kaggle")
    print("\n2. Get API credentials:")
    print("   - Go to https://www.kaggle.com/account")
    print("   - Create new API token")
    print("   - Place kaggle.json in ~/.kaggle/ (or C:\\Users\\<user>\\.kaggle\\ on Windows)")
    print("\n3. Download dataset:")
    print(f"   kaggle datasets download -d {dataset_name}")
    print("\n4. Extract and use the CSV file with price_predictor.py")
    print("\nPopular datasets for price prediction:")
    print("  - GPU prices: Try searching 'gpu prices' on Kaggle")
    print("  - Stock data: 'stock market data'")
    print("  - Cryptocurrency: 'bitcoin ethereum prices'")
    print("  - Real estate: 'house prices'")
    print("=" * 60)


def main():
    """Generate sample datasets for testing"""
    print("=" * 60)
    print("DATA GENERATOR - Create Sample Price Datasets")
    print("=" * 60)
    
    generator = DataGenerator()
    
    # Generate all sample datasets
    print("\n1. Generating GPU price data...")
    generator.generate_gpu_prices(days=365, save_path='sample_gpu_prices.csv')
    
    print("\n2. Generating retro game price data...")
    generator.generate_retro_game_prices(days=365, save_path='sample_retro_game_prices.csv')
    
    print("\n3. Generating stock price data...")
    generator.generate_stock_prices(days=365, save_path='sample_stock_prices.csv')
    
    print("\n4. Generating default sample data...")
    generator.generate_gpu_prices(days=365, save_path='sample_price_data.csv')
    
    print("\n" + "=" * 60)
    print("SAMPLE DATA GENERATION COMPLETE!")
    print("=" * 60)
    print("\nGenerated files:")
    print("  - sample_gpu_prices.csv")
    print("  - sample_retro_game_prices.csv")
    print("  - sample_stock_prices.csv")
    print("  - sample_price_data.csv (default)")
    print("\nUse these files with price_predictor.py:")
    print("  python price_predictor.py --data sample_gpu_prices.csv")


if __name__ == "__main__":
    main()
