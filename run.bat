@echo off
REM Quick launcher script for Windows
REM Makes it easy to run the price predictor

echo ========================================
echo   Niche Price Trend Predictor Launcher
echo ========================================
echo.

:menu
echo Select an option:
echo.
echo 1. Generate sample data
echo 2. Run predictor (default dataset)
echo 3. Run predictor (GPU prices)
echo 4. Run predictor (Retro games)
echo 5. Run predictor (Stocks)
echo 6. Run interactive demo
echo 7. Exit
echo.

set /p choice="Enter your choice (1-7): "

if "%choice%"=="1" goto generate
if "%choice%"=="2" goto default
if "%choice%"=="3" goto gpu
if "%choice%"=="4" goto games
if "%choice%"=="5" goto stocks
if "%choice%"=="6" goto demo
if "%choice%"=="7" goto end

echo Invalid choice!
goto menu

:generate
echo.
echo Generating sample data...
.venv\Scripts\python.exe data_sources.py
echo.
pause
goto menu

:default
echo.
echo Running predictor with default dataset...
.venv\Scripts\python.exe price_predictor.py
echo.
pause
goto menu

:gpu
echo.
echo Running predictor with GPU price data...
.venv\Scripts\python.exe price_predictor.py --data sample_gpu_prices.csv
echo.
pause
goto menu

:games
echo.
echo Running predictor with Retro Game price data...
.venv\Scripts\python.exe price_predictor.py --data sample_retro_game_prices.csv
echo.
pause
goto menu

:stocks
echo.
echo Running predictor with Stock price data...
.venv\Scripts\python.exe price_predictor.py --data sample_stock_prices.csv
echo.
pause
goto menu

:demo
echo.
echo Running interactive demo...
.venv\Scripts\python.exe demo.py
echo.
pause
goto menu

:end
echo.
echo Goodbye!
echo.
