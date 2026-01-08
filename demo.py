"""
Interactive Price Predictor Demo
Run this script for a step-by-step demonstration of the prediction pipeline
"""

from price_predictor import PricePredictor
from data_sources import DataGenerator
import pandas as pd

def interactive_demo():
    """
    Interactive demonstration of the price prediction system
    """
    print("=" * 70)
    print(" 🎯 INTERACTIVE PRICE PREDICTION DEMO 🎯")
    print("=" * 70)
    print("\nThis demo will walk you through the entire prediction process!\n")
    
    # Step 1: Choose dataset
    print("=" * 70)
    print("STEP 1: Choose Your Dataset")
    print("=" * 70)
    print("\nAvailable datasets:")
    print("  1. GPU Prices (NVIDIA RTX 4070)")
    print("  2. Retro Game Prices (Pokemon Crystal)")
    print("  3. Stock Prices (Tech Stock)")
    print("  4. Generate custom data")
    
    choice = input("\nEnter your choice (1-4) [default: 1]: ").strip() or "1"
    
    dataset_map = {
        "1": "sample_gpu_prices.csv",
        "2": "sample_retro_game_prices.csv",
        "3": "sample_stock_prices.csv"
    }
    
    if choice == "4":
        print("\n--- Custom Data Generation ---")
        days = int(input("Number of days (default: 365): ") or "365")
        base_price = float(input("Base price (default: 100): ") or "100")
        trend = float(input("Daily trend (default: 0.5): ") or "0.5")
        volatility = float(input("Volatility (default: 10): ") or "10")
        item_name = input("Item name (default: Custom Item): ") or "Custom Item"
        
        generator = DataGenerator()
        generator.generate_custom_data(
            days=days,
            base_price=base_price,
            trend=trend,
            volatility=volatility,
            item_name=item_name,
            save_path='custom_interactive.csv'
        )
        data_file = 'custom_interactive.csv'
    else:
        data_file = dataset_map.get(choice, "sample_gpu_prices.csv")
    
    # Step 2: Preview the data
    print("\n" + "=" * 70)
    print("STEP 2: Data Preview")
    print("=" * 70)
    
    df = pd.read_csv(data_file)
    print(f"\nDataset: {data_file}")
    print(f"Total records: {len(df)}")
    print(f"\nFirst 5 rows:")
    print(df.head())
    print(f"\nLast 5 rows:")
    print(df.tail())
    print(f"\nPrice statistics:")
    print(df['price'].describe())
    
    input("\nPress Enter to continue with prediction...")
    
    # Step 3: Run prediction
    print("\n" + "=" * 70)
    print("STEP 3: Running Price Prediction")
    print("=" * 70)
    
    predictor = PricePredictor(data_file)
    predictor.run_pipeline()
    
    # Step 4: Summary
    print("\n" + "=" * 70)
    print("DEMO COMPLETE! 🎉")
    print("=" * 70)
    print("\nWhat you learned:")
    print("  ✅ How to load and preview price data")
    print("  ✅ Data cleaning and feature engineering")
    print("  ✅ Training a linear regression model")
    print("  ✅ Evaluating model performance")
    print("  ✅ Making future predictions")
    print("  ✅ Creating visualizations")
    print("\nCheck 'price_prediction.png' for the visualization!")
    print("\nNext steps:")
    print("  - Try different datasets")
    print("  - Adjust parameters in price_predictor.py")
    print("  - Use your own CSV data")
    print("  - Explore more advanced models")
    print("=" * 70)


def compare_datasets():
    """
    Compare predictions across all sample datasets
    """
    print("=" * 70)
    print(" 📊 DATASET COMPARISON DEMO 📊")
    print("=" * 70)
    
    datasets = {
        "GPU Prices": "sample_gpu_prices.csv",
        "Retro Games": "sample_retro_game_prices.csv",
        "Stock Prices": "sample_stock_prices.csv"
    }
    
    results = []
    
    for name, file in datasets.items():
        print(f"\n{'=' * 70}")
        print(f"Analyzing: {name}")
        print('=' * 70)
        
        predictor = PricePredictor(file)
        predictor.load_data()
        predictor.clean_data()
        predictor.feature_engineering()
        predictor.split_data()
        predictor.train_model()
        predictor.predict()
        mse, rmse, r2, mape = predictor.evaluate_model()
        
        results.append({
            'Dataset': name,
            'Slope ($/day)': f"{predictor.model.coef_[0]:.4f}",
            'R² Score': f"{r2:.4f}",
            'MAPE': f"{mape:.2f}%",
            'RMSE': f"${rmse:.2f}"
        })
    
    print("\n" + "=" * 70)
    print("COMPARISON SUMMARY")
    print("=" * 70)
    
    df_results = pd.DataFrame(results)
    print("\n" + df_results.to_string(index=False))
    
    print("\n" + "=" * 70)
    print("INSIGHTS")
    print("=" * 70)
    print("\n💡 Key Observations:")
    print("  - Higher R² = better model fit")
    print("  - Lower MAPE = more accurate predictions")
    print("  - Slope shows price change per day")
    print("  - Different items have different predictability")
    print("=" * 70)


if __name__ == "__main__":
    print("\n🎮 Choose Demo Mode:")
    print("  1. Interactive Demo (recommended for first-time)")
    print("  2. Compare All Datasets")
    print("  3. Run both")
    
    mode = input("\nEnter choice (1-3) [default: 1]: ").strip() or "1"
    
    if mode == "1":
        interactive_demo()
    elif mode == "2":
        compare_datasets()
    elif mode == "3":
        interactive_demo()
        input("\n\nPress Enter to continue to comparison demo...")
        compare_datasets()
    else:
        print("Invalid choice, running interactive demo...")
        interactive_demo()
