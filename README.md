# 📈 Niche Price Trend Predictor

A machine learning project that predicts price trends for niche items (GPUs, retro games, stocks, etc.) using Linear Regression.

## 🎯 Project Goal

Predict the price/trend of niche items such as:
- Specific GPU prices
- Retro game prices
- Stock patterns
- Any time-series price data

## 🚀 Quick Start

### 1. Installation

All dependencies are already installed in the virtual environment:
- pandas
- matplotlib
- scikit-learn

### 2. Generate Sample Data

```bash
python data_sources.py
```

This creates 4 sample datasets:
- `sample_gpu_prices.csv` - NVIDIA RTX 4070 prices
- `sample_retro_game_prices.csv` - Pokemon Crystal prices
- `sample_stock_prices.csv` - Generic tech stock
- `sample_price_data.csv` - Default dataset

### 3. Run the Predictor

```bash
# Use default data
python price_predictor.py

# Or specify a dataset
python price_predictor.py --data sample_gpu_prices.csv
```

## 📊 Project Phases

### Phase 1: Data Acquisition ✅
- **Libraries**: pandas, matplotlib, scikit-learn
- **Data Sources**: 
  - Sample data generators (GPU, games, stocks)
  - Kaggle datasets (instructions provided)
  - Custom CSV files

### Phase 2: Feature Engineering ✅
- **Data Cleaning**: Removes null values using `df.dropna()`
- **Date Conversion**: Converts dates to "Days since start" for numerical processing
- **Train/Test Split**: 80% training, 20% testing

### Phase 3: Modeling & Visualization ✅
- **Training**: Linear Regression with `sklearn.linear_model.LinearRegression`
- **Prediction**: Generates predictions on test data
- **Visualization**: Creates 2 plots:
  1. Price trend with regression line
  2. Actual vs Predicted scatter plot
- **Metrics**: 
  - Mean Squared Error (MSE)
  - Root Mean Squared Error (RMSE)
  - R² Score
  - Mean Absolute Percentage Error (MAPE)

## 📁 Project Structure

```
nichetrends-LR/
├── price_predictor.py          # Main prediction pipeline
├── data_sources.py              # Data generation & acquisition helper
├── sample_price_data.csv        # Default sample dataset
├── sample_gpu_prices.csv        # GPU price samples
├── sample_retro_game_prices.csv # Retro game price samples
├── sample_stock_prices.csv      # Stock price samples
├── price_prediction.png         # Output visualization
└── README.md                    # This file
```

## 🔧 Usage Examples

### Basic Usage
```bash
python price_predictor.py --data sample_price_data.csv
```

### Custom Column Names
```bash
python price_predictor.py --data my_data.csv --date-col transaction_date --price-col value
```

### Generate Custom Data
```python
from data_sources import DataGenerator

generator = DataGenerator()

# Custom parameters
generator.generate_custom_data(
    days=180,
    base_price=200,
    trend=1.5,          # $1.50 increase per day
    volatility=20,      # ±$20 random fluctuation
    item_name='Rare Sneakers',
    save_path='sneaker_prices.csv'
)
```

## 📈 Sample Output

```
============================================================
NICHE PRICE TREND PREDICTOR
============================================================

--- Model Evaluation ---
Mean Squared Error (MSE): 786.25
Root Mean Squared Error (RMSE): 28.04
R² Score: 0.7935
Mean Absolute Percentage Error (MAPE): 3.90%

--- Future Predictions (Next 30 days) ---
Days from Start      Predicted Price
----------------------------------------
365                  $681.40
366                  $681.88
367                  $682.37
...
```

## 📊 Understanding the Metrics

- **MSE (Mean Squared Error)**: Average squared difference between predictions and actual values. Lower is better.
- **RMSE (Root Mean Squared Error)**: Square root of MSE, in same units as price. Easier to interpret.
- **R² Score**: How well the model fits the data (0-1). Higher is better. 0.79 means 79% of variance is explained.
- **MAPE (Mean Absolute Percentage Error)**: Average percentage error. 3.90% means predictions are typically off by 3.9%.

## 🌐 Using Real Data from Kaggle

1. Install Kaggle API:
```bash
pip install kaggle
```

2. Get API credentials:
   - Go to https://www.kaggle.com/account
   - Create new API token
   - Place `kaggle.json` in `~/.kaggle/` directory

3. Download datasets:
```bash
kaggle datasets download -d <dataset-name>
```

4. Popular datasets for price prediction:
   - GPU prices: Search "gpu prices" on Kaggle
   - Stock data: "stock market data"
   - Cryptocurrency: "bitcoin ethereum prices"
   - Real estate: "house prices"

## 🎨 Visualization

The script generates `price_prediction.png` with two plots:

1. **Price Trend**: Shows all data points, test data highlighted, and the regression line
2. **Actual vs Predicted**: Scatter plot comparing predictions to actual values

## 🔮 Future Predictions

The model automatically predicts prices for the next 30 days based on the learned trend.

## 📝 CSV Format Requirements

Your CSV file should have at minimum:
- A **date column** (any standard date format)
- A **price column** (numeric values)

Example:
```csv
date,price,item
2025-01-01,500.00,Item Name
2025-01-02,505.50,Item Name
2025-01-03,510.00,Item Name
```

## 🛠️ Customization

### Modify the Training/Test Split
Edit the `test_size` parameter in `price_predictor.py`:
```python
self.split_data(target_column=price_column, test_size=0.3)  # 30% test
```

### Change Future Prediction Range
Modify the `days_ahead` parameter:
```python
self.predict_future(days_ahead=60)  # Predict 60 days ahead
```

## 📚 Learning Outcomes

This project demonstrates:
- ✅ Data acquisition and cleaning
- ✅ Feature engineering for time-series data
- ✅ Train/test splitting
- ✅ Linear regression modeling
- ✅ Model evaluation metrics
- ✅ Data visualization with matplotlib
- ✅ Object-oriented programming in Python
- ✅ Command-line argument parsing

## 🤝 Contributing

Feel free to:
- Add new data sources
- Implement different regression models (Polynomial, Ridge, Lasso)
- Improve visualization
- Add cross-validation
- Implement hyperparameter tuning

## 📄 License

This project is for educational purposes.

## 🎓 Next Steps

To improve the model:
1. Try **Polynomial Regression** for non-linear trends
2. Add **more features** (day of week, month, external factors)
3. Implement **cross-validation** for better evaluation
4. Try **other algorithms** (Random Forest, LSTM for time-series)
5. Add **confidence intervals** to predictions
6. Implement **automated data collection** from APIs

---

**Built with ❤️ for learning Machine Learning**
