# Quick Start Guide

Get your Civic Voice Classification API up and running in minutes!

## 🚀 Quick Setup

### 1. Clone the Repository
```bash
git clone https://github.com/2024021129-crypto/New-civic-voice.git
cd New-civic-voice
```

### 2. Set up Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the API Locally
```bash
uvicorn main:app --reload
```

### 5. Test the API
Open your browser and go to:
- **API Documentation**: http://localhost:8000/docs
- **Web Interface**: Open `index.html` in your browser
- **Health Check**: http://localhost:8000/health

## 🎯 Quick Test

1. **Using the Web Interface**:
   - Open `index.html` in your browser
   - Upload an audio file (MP3, WAV, etc.)
   - Get instant classification results!

2. **Using curl**:
   ```bash
   curl -X POST "http://localhost:8000/predict" \
        -H "Content-Type: multipart/form-data" \
        -F "file=@path/to/your/audio.mp3"
   ```

3. **Using the Test Script**:
   ```bash
   python test_api.py
   ```

## 🌐 Deploy to Vercel

### Prerequisites
```bash
npm install -g vercel
```

### Deploy
```bash
# Run the deployment script
.\deploy.bat

# Or manually
vercel --prod
```

## 📊 Model Information

- **Input**: Audio files (MP3, WAV, M4A, OGG, FLAC)
- **Output**: Classification into 3 categories:
  - 🗑️ **Garbage** - Waste management complaints
  - 🕳️ **Potholes** - Road infrastructure issues  
  - 💡 **Streetlight** - Street lighting problems
- **Accuracy**: ~41.73% (can be improved with more data)

## 🛠️ Customization

### Add Your Own Data
1. Create audio dataset following the structure in `DATA_STRUCTURE.md`
2. Run the Jupyter notebook `voice_classification.ipynb`
3. Save the new model using the provided script
4. Redeploy the API

### Modify Classes
1. Update `class_names` in `main.py`
2. Retrain the model with new categories
3. Update the frontend if needed

## 📚 Available Files

- `main.py` - FastAPI application
- `voice_classification.ipynb` - Model training notebook  
- `index.html` - Web testing interface
- `requirements.txt` - Python dependencies
- `vercel.json` - Vercel deployment config
- `voice_model.h5` - Trained model (ready to use!)
- `test_api.py` - API testing script
- `deploy.bat` / `deploy.sh` - Deployment scripts

## 🆘 Troubleshooting

### Common Issues:

1. **Import Errors**: Make sure virtual environment is activated
2. **Model Not Found**: Ensure `voice_model.h5` exists in project root
3. **Port Already in Use**: Change port with `uvicorn main:app --port 8001`
4. **Large File Upload**: Check file size limits in `main.py`

### Need Help?

- Check the full documentation in `README.md`
- Review error logs in the terminal
- Test with the provided `test_api.py` script
- Ensure all dependencies are installed correctly

## 🎉 You're Ready!

Your Civic Voice Classification API is now running! Upload audio files and get instant civic complaint classifications. Perfect for:

- Municipal complaint systems
- Smart city applications  
- Voice-based civic engagement tools
- Automated complaint routing

Happy coding! 🚀