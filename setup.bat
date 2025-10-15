@echo off
REM E-commerce Product Recommender Startup Script for Windows

echo 🚀 Starting E-commerce Product Recommender...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed. Please install Node.js 16 or higher.
    pause
    exit /b 1
)

REM Check if .env file exists
if not exist .env (
    echo ⚠️  .env file not found. Creating from template...
    copy env.example .env
    echo 📝 Please edit .env file and add your OpenAI API key
)

REM Install Python dependencies
echo 📦 Installing Python dependencies...
pip install -r requirements.txt

REM Initialize database
echo 🗄️  Initializing database...
python app.py --init-db

REM Install frontend dependencies
echo 📦 Installing frontend dependencies...
cd frontend
npm install
cd ..

echo ✅ Setup complete!
echo.
echo To start the application:
echo 1. Backend: python app.py
echo 2. Frontend: cd frontend ^&^& npm start
echo.
echo 🌐 Backend will run on http://localhost:5000
echo 🌐 Frontend will run on http://localhost:3000
pause
