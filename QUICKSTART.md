# 🚀 QUICK START GUIDE

## Get Started in 3 Steps

### Step 1: Generate Sample Data
```bash
python data_sources.py
```

### Step 2: Run the Predictor
```bash
python price_predictor.py
```

### Step 3: View Results
- Check the console output for metrics
- Open `price_prediction.png` to see the visualization

## What You'll See

✅ **Data loading and cleaning stats**  
✅ **Feature engineering summary**  
✅ **Model training results (slope & intercept)**  
✅ **Performance metrics** (MSE, RMSE, R², MAPE)  
✅ **Beautiful visualization** saved as PNG  
✅ **30-day future price predictions**

## Try Different Datasets

```bash
# GPU prices (volatile market)
python price_predictor.py --data sample_gpu_prices.csv

# Retro games (steady appreciation)
python price_predictor.py --data sample_retro_game_prices.csv

# Stocks (random walk)
python price_predictor.py --data sample_stock_prices.csv
```

## Understanding Your Results

### Good Model Indicators
- **R² Score > 0.7**: Model explains 70%+ of price variance
- **MAPE < 10%**: Predictions typically within 10% of actual
- **Regression line follows the trend**: Visual confirmation

### What the Slope Tells You
- **Positive slope**: Price is increasing over time
- **Negative slope**: Price is decreasing over time
- **Value**: How much price changes per day (e.g., 0.48 = $0.48/day)

## Next: Use Your Own Data

1. Create a CSV with columns: `date`, `price`
2. Run: `python price_predictor.py --data your_file.csv`

Example CSV format:
```csv
date,price
2024-01-01,100.50
2024-01-02,102.30
2024-01-03,101.80
```

---

**That's it! You now have a working ML price predictor! 🎉**
