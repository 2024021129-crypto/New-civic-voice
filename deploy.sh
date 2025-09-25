#!/bin/bash

# Deployment script for Civic Voice Classification API to Vercel

echo "🚀 Civic Voice Classification API - Vercel Deployment Script"
echo "============================================================"

# Check if Vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI not found. Installing..."
    npm install -g vercel
fi

# Check if model file exists
if [ ! -f "voice_model.h5" ]; then
    echo "❌ Model file 'voice_model.h5' not found!"
    echo "Please run the Jupyter notebook and save the model first."
    exit 1
fi

echo "✅ Model file found: voice_model.h5"

# Check file size (Vercel has size limits)
model_size=$(du -m "voice_model.h5" | cut -f1)
echo "📊 Model size: ${model_size}MB"

if [ $model_size -gt 50 ]; then
    echo "⚠️  Warning: Model size is ${model_size}MB, which might exceed Vercel limits."
    echo "Consider optimizing your model or using model compression."
fi

# Login to Vercel (if not already logged in)
echo "🔐 Checking Vercel authentication..."
if ! vercel whoami &> /dev/null; then
    echo "Please login to Vercel:"
    vercel login
fi

echo "✅ Vercel authentication successful"

# Deploy to Vercel
echo "🚀 Deploying to Vercel..."
vercel --prod

# Get deployment URL
echo "✅ Deployment completed!"
echo ""
echo "📝 Next steps:"
echo "1. Copy your deployment URL from above"
echo "2. Update the API_BASE_URL in index.html with your deployment URL"
echo "3. Test your API at: [your-url]/docs"
echo "4. Use the web interface by opening index.html in a browser"
echo ""
echo "🎉 Your Civic Voice Classification API is now live!"