#!/bin/bash
# Quick launcher script for Linux/Mac
# Makes it easy to run the price predictor

echo "========================================"
echo "  Niche Price Trend Predictor Launcher"
echo "========================================"
echo ""

while true; do
    echo "Select an option:"
    echo ""
    echo "1. Generate sample data"
    echo "2. Run predictor (default dataset)"
    echo "3. Run predictor (GPU prices)"
    echo "4. Run predictor (Retro games)"
    echo "5. Run predictor (Stocks)"
    echo "6. Run interactive demo"
    echo "7. Exit"
    echo ""
    
    read -p "Enter your choice (1-7): " choice
    
    case $choice in
        1)
            echo ""
            echo "Generating sample data..."
            python data_sources.py
            echo ""
            read -p "Press Enter to continue..."
            ;;
        2)
            echo ""
            echo "Running predictor with default dataset..."
            python price_predictor.py
            echo ""
            read -p "Press Enter to continue..."
            ;;
        3)
            echo ""
            echo "Running predictor with GPU price data..."
            python price_predictor.py --data sample_gpu_prices.csv
            echo ""
            read -p "Press Enter to continue..."
            ;;
        4)
            echo ""
            echo "Running predictor with Retro Game price data..."
            python price_predictor.py --data sample_retro_game_prices.csv
            echo ""
            read -p "Press Enter to continue..."
            ;;
        5)
            echo ""
            echo "Running predictor with Stock price data..."
            python price_predictor.py --data sample_stock_prices.csv
            echo ""
            read -p "Press Enter to continue..."
            ;;
        6)
            echo ""
            echo "Running interactive demo..."
            python demo.py
            echo ""
            read -p "Press Enter to continue..."
            ;;
        7)
            echo ""
            echo "Goodbye!"
            echo ""
            exit 0
            ;;
        *)
            echo "Invalid choice!"
            ;;
    esac
done
