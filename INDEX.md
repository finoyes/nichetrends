# 🎯 Niche Price Trend Predictor - START HERE

## 👋 Welcome!

You've just built a complete machine learning price prediction system! This document will help you get started quickly.

---

## 🚀 Fastest Way to Start (30 seconds)

### Windows:
```bash
run.bat
```

### Linux/Mac:
```bash
chmod +x run.sh
./run.sh
```

Then select option 2 to run the predictor with sample data!

---

## 📚 Which File Should I Read?

### 🎯 **Just Want to Try It?**
→ Read [QUICKSTART.md](QUICKSTART.md)

### 📖 **Want Full Documentation?**
→ Read [README.md](README.md)

### 🎓 **Want to Understand the Project?**
→ Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

### 💻 **Want to Code?**
→ Open [price_predictor.py](price_predictor.py)

---

## 🏃 Quick Commands

```bash
# Generate sample data (do this first!)
python data_sources.py

# Run the predictor
python price_predictor.py

# Try different datasets
python price_predictor.py --data sample_gpu_prices.csv
python price_predictor.py --data sample_retro_game_prices.csv
python price_predictor.py --data sample_stock_prices.csv

# Interactive demo
python demo.py
```

---

## 📁 What's in This Project?

### 🔥 Main Files (Start Here)
- **price_predictor.py** - The core prediction engine
- **data_sources.py** - Generate sample data
- **demo.py** - Interactive walkthrough

### 📖 Documentation
- **QUICKSTART.md** - Get started in 3 steps
- **README.md** - Complete documentation
- **PROJECT_SUMMARY.md** - Project overview and achievements
- **INDEX.md** - This file!

### 📊 Data Files
- **sample_price_data.csv** - Default dataset (GPU prices)
- **sample_gpu_prices.csv** - NVIDIA RTX 4070 prices
- **sample_retro_game_prices.csv** - Pokemon Crystal prices
- **sample_stock_prices.csv** - Tech stock prices

### 🛠️ Helper Files
- **run.bat** - Windows launcher (easy menu)
- **run.sh** - Linux/Mac launcher (easy menu)
- **requirements.txt** - Python dependencies

### 📊 Output
- **price_prediction.png** - Visualization (created after running)

---

## 🎯 Common Tasks

### Task 1: First Time Running
```bash
# Step 1: Generate data (already done, but you can regenerate)
python data_sources.py

# Step 2: Run prediction
python price_predictor.py

# Step 3: Check output
# - Look at terminal for metrics
# - Open price_prediction.png for charts
```

### Task 2: Use Your Own Data
```bash
# Create a CSV file with columns: date, price
# Example: my_prices.csv

# Run predictor
python price_predictor.py --data my_prices.csv
```

### Task 3: Customize Predictions
Edit `price_predictor.py` and modify:
- Test/train split ratio (line ~100)
- Future prediction days (line ~200)
- Visualization style (line ~150)

---

## ✅ What This Project Does

1. **Loads price data** from CSV files
2. **Cleans the data** (removes null values)
3. **Engineers features** (converts dates to numbers)
4. **Splits data** into training (80%) and testing (20%)
5. **Trains a Linear Regression model**
6. **Makes predictions** on test data
7. **Evaluates performance** (MSE, RMSE, R², MAPE)
8. **Creates visualizations** (charts showing trends)
9. **Predicts future prices** (next 30 days)

---

## 📊 Understanding the Output

When you run the predictor, you'll see:

### Console Output
```
Mean Squared Error (MSE): 786.25
Root Mean Squared Error (RMSE): $28.04
R² Score: 0.7935
Mean Absolute Percentage Error (MAPE): 3.90%
```

**What this means:**
- **R² = 0.79** → Model explains 79% of price changes (Good!)
- **MAPE = 3.9%** → Predictions within 4% of actual prices (Excellent!)
- **RMSE = $28** → Average error is $28 per prediction

### Visualization (price_prediction.png)
- **Left chart**: Shows price trend over time with regression line
- **Right chart**: Actual vs predicted prices (should follow diagonal line)

---

## 🎓 Learning Path

### Beginner → Start Here
1. Run `python demo.py`
2. Choose option 1 (Interactive Demo)
3. Follow the prompts
4. Read QUICKSTART.md

### Intermediate → Explore Code
1. Read price_predictor.py
2. Understand the PricePredictor class
3. Try modifying parameters
4. Read README.md for details

### Advanced → Extend Project
1. Add new features (day of week, seasonality)
2. Try polynomial regression
3. Implement cross-validation
4. Add new data sources
5. Build a web interface

---

## 🆘 Troubleshooting

### "Module not found" error
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### "File not found" error
```bash
# Generate sample data first
python data_sources.py
```

### "Python not found" error
```bash
# Make sure you're using the virtual environment
# Windows:
.venv\Scripts\python.exe price_predictor.py

# Linux/Mac:
.venv/bin/python price_predictor.py
```

### Visualization doesn't open
- The PNG file is saved, check the folder
- Open `price_prediction.png` manually

---

## 🎯 Next Steps

### Easy Wins
- [ ] Try all three sample datasets
- [ ] Run the interactive demo
- [ ] Create your own CSV data
- [ ] Modify the trend parameters

### Learn More
- [ ] Understand what R² score means
- [ ] Learn about overfitting/underfitting
- [ ] Study the visualization code
- [ ] Read about Linear Regression math

### Advanced Projects
- [ ] Add multiple features (multivariate regression)
- [ ] Try different algorithms (Random Forest, etc.)
- [ ] Build a web dashboard
- [ ] Connect to live APIs for real data
- [ ] Add confidence intervals
- [ ] Implement time-series forecasting (ARIMA)

---

## 🔗 Quick Reference

| Want to... | Use this command |
|-----------|------------------|
| Start quickly | `run.bat` or `./run.sh` |
| Generate data | `python data_sources.py` |
| Run prediction | `python price_predictor.py` |
| Interactive mode | `python demo.py` |
| Use own data | `python price_predictor.py --data myfile.csv` |
| Get help | `python price_predictor.py --help` |

---

## 📞 Files Quick Reference

```
nichetrends-LR/
│
├── 🚀 START HERE
│   ├── INDEX.md ← You are here!
│   └── QUICKSTART.md ← Quick start guide
│
├── 🔥 MAIN SCRIPTS
│   ├── price_predictor.py ← Core engine
│   ├── data_sources.py ← Data generation
│   └── demo.py ← Interactive demo
│
├── 📖 DOCUMENTATION
│   ├── README.md ← Full docs
│   └── PROJECT_SUMMARY.md ← Project overview
│
├── 📊 DATA
│   ├── sample_price_data.csv
│   ├── sample_gpu_prices.csv
│   ├── sample_retro_game_prices.csv
│   └── sample_stock_prices.csv
│
└── 🛠️ HELPERS
    ├── run.bat ← Windows launcher
    ├── run.sh ← Linux/Mac launcher
    └── requirements.txt ← Dependencies
```

---

## 💡 Pro Tips

1. **Always generate data first** if files are missing
2. **Check the visualization** - it tells you a lot about model quality
3. **Compare different datasets** - see how predictability varies
4. **Read the metrics** - R² and MAPE are most important
5. **Try your own data** - that's where real learning happens

---

## 🎉 You're Ready!

Pick one:

→ **Want to try it now?** Run: `python demo.py`  
→ **Want to understand it?** Read: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)  
→ **Want full control?** Read: [README.md](README.md)  

**Happy Predicting! 🚀**

---

*Built with Python, scikit-learn, pandas, and matplotlib*  
*Perfect for learning Machine Learning and Linear Regression*
