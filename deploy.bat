@echo off
echo 🚀 Civic Voice Classification API - Vercel Deployment Script
echo ============================================================

REM Check if Vercel CLI is installed
where vercel >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Vercel CLI not found. Please install it first:
    echo npm install -g vercel
    pause
    exit /b 1
)

REM Check if model file exists
if not exist "voice_model.h5" (
    echo ❌ Model file 'voice_model.h5' not found!
    echo Please run the Jupyter notebook and save the model first.
    pause
    exit /b 1
)

echo ✅ Model file found: voice_model.h5

REM Check if requirements.txt exists
if not exist "requirements.txt" (
    echo ❌ requirements.txt not found!
    pause
    exit /b 1
)

echo ✅ Requirements file found

REM Check if main.py exists
if not exist "main.py" (
    echo ❌ main.py not found!
    pause
    exit /b 1
)

echo ✅ FastAPI application found

REM Check if vercel.json exists
if not exist "vercel.json" (
    echo ❌ vercel.json not found!
    pause
    exit /b 1
)

echo ✅ Vercel configuration found

REM Login to Vercel (if not already logged in)
echo 🔐 Checking Vercel authentication...
vercel whoami >nul 2>&1
if %errorlevel% neq 0 (
    echo Please login to Vercel:
    vercel login
)

echo ✅ Vercel authentication successful

REM Deploy to Vercel
echo 🚀 Deploying to Vercel...
vercel --prod

echo.
echo ✅ Deployment completed!
echo.
echo 📝 Next steps:
echo 1. Copy your deployment URL from above
echo 2. Update the API_BASE_URL in index.html with your deployment URL
echo 3. Test your API at: [your-url]/docs
echo 4. Use the web interface by opening index.html in a browser
echo.
echo 🎉 Your Civic Voice Classification API is now live!
echo.
pause