from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import numpy as np
import librosa
import tensorflow as tf
from tensorflow.keras.models import load_model
import os
import tempfile
import json
from typing import Dict, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Civic Voice Classification API",
    description="API for classifying civic complaints from voice recordings",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for model and classes
model = None
class_names = ["garbage", "potholes", "streetlight"]

def extract_features(audio_data, sr):
    """
    Extract MFCC features from audio data
    """
    try:
        # Extract MFCC features
        mfccs = librosa.feature.mfcc(y=audio_data, sr=sr, n_mfcc=40)
        mfccs_scaled = np.mean(mfccs.T, axis=0)  # Average pooling
        return mfccs_scaled
    except Exception as e:
        logger.error(f"Error extracting features: {str(e)}")
        return None

def load_trained_model():
    """
    Load the trained model. In production, this would load from a saved model file.
    For now, we'll create a simple model structure that can be replaced with your trained model.
    """
    global model
    try:
        # Try to load saved model if it exists
        if os.path.exists("voice_model.h5"):
            model = load_model("voice_model.h5")
            logger.info("Loaded saved model successfully")
        else:
            # Create a placeholder model structure (replace with your actual trained model)
            from tensorflow.keras.models import Sequential
            from tensorflow.keras.layers import Dense, Dropout
            
            model = Sequential([
                Dense(256, activation='relu', input_shape=(40,)),
                Dropout(0.3),
                Dense(128, activation='relu'),
                Dropout(0.3),
                Dense(3, activation='softmax')  # 3 classes
            ])
            model.compile(loss='sparse_categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
            logger.warning("Created placeholder model - replace with your trained model")
        
        return True
    except Exception as e:
        logger.error(f"Error loading model: {str(e)}")
        return False

@app.on_event("startup")
async def startup_event():
    """Initialize the model on startup"""
    success = load_trained_model()
    if not success:
        logger.error("Failed to load model on startup")

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Civic Voice Classification API",
        "version": "1.0.0",
        "endpoints": {
            "/predict": "POST - Upload audio file for classification",
            "/health": "GET - Health check",
            "/classes": "GET - Get available classification classes"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    model_status = "loaded" if model is not None else "not_loaded"
    return {
        "status": "healthy",
        "model_status": model_status,
        "classes": class_names
    }

@app.get("/classes")
async def get_classes():
    """Get available classification classes"""
    return {
        "classes": class_names,
        "total_classes": len(class_names)
    }

@app.post("/predict")
async def predict_voice(file: UploadFile = File(...)):
    """
    Predict the class of an uploaded audio file
    """
    try:
        # Validate file type
        if not file.content_type or not file.content_type.startswith('audio'):
            # Also accept common audio file extensions
            allowed_extensions = ['.mp3', '.wav', '.m4a', '.ogg', '.flac']
            if not any(file.filename.lower().endswith(ext) for ext in allowed_extensions):
                raise HTTPException(
                    status_code=400, 
                    detail="Invalid file type. Please upload an audio file (.mp3, .wav, .m4a, .ogg, .flac)"
                )

        # Check if model is loaded
        if model is None:
            raise HTTPException(
                status_code=500,
                detail="Model not loaded. Please check server configuration."
            )

        # Read the uploaded file
        audio_bytes = await file.read()
        
        # Create a temporary file to process the audio
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
            temp_file.write(audio_bytes)
            temp_file_path = temp_file.name

        try:
            # Load and process the audio file
            audio_data, sample_rate = librosa.load(temp_file_path, sr=None)
            
            # Extract features
            features = extract_features(audio_data, sample_rate)
            
            if features is None:
                raise HTTPException(
                    status_code=400,
                    detail="Could not extract features from the audio file"
                )

            # Make prediction
            features = np.expand_dims(features, axis=0)
            predictions = model.predict(features, verbose=0)
            
            # Get the predicted class and confidence
            class_index = np.argmax(predictions)
            confidence = float(np.max(predictions))
            predicted_class = class_names[class_index]
            
            # Get all class probabilities
            class_probabilities = {}
            for i, class_name in enumerate(class_names):
                class_probabilities[class_name] = float(predictions[0][i])
            
            # Prepare response
            response = {
                "predicted_class": predicted_class,
                "confidence": confidence,
                "class_probabilities": class_probabilities,
                "audio_info": {
                    "filename": file.filename,
                    "duration_seconds": len(audio_data) / sample_rate,
                    "sample_rate": sample_rate,
                    "audio_length": len(audio_data)
                }
            }
            
            return JSONResponse(content=response)
            
        finally:
            # Clean up temporary file
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing audio file: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing audio file: {str(e)}"
        )

@app.post("/predict-batch")
async def predict_batch(files: list[UploadFile] = File(...)):
    """
    Predict classes for multiple audio files
    """
    if len(files) > 10:  # Limit batch size
        raise HTTPException(
            status_code=400,
            detail="Maximum 10 files allowed per batch"
        )
    
    results = []
    
    for file in files:
        try:
            # Process each file individually
            audio_bytes = await file.read()
            
            with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
                temp_file.write(audio_bytes)
                temp_file_path = temp_file.name

            try:
                audio_data, sample_rate = librosa.load(temp_file_path, sr=None)
                features = extract_features(audio_data, sample_rate)
                
                if features is not None:
                    features = np.expand_dims(features, axis=0)
                    predictions = model.predict(features, verbose=0)
                    
                    class_index = np.argmax(predictions)
                    confidence = float(np.max(predictions))
                    predicted_class = class_names[class_index]
                    
                    results.append({
                        "filename": file.filename,
                        "predicted_class": predicted_class,
                        "confidence": confidence,
                        "status": "success"
                    })
                else:
                    results.append({
                        "filename": file.filename,
                        "status": "error",
                        "error": "Could not extract features"
                    })
                    
            finally:
                if os.path.exists(temp_file_path):
                    os.unlink(temp_file_path)
                    
        except Exception as e:
            results.append({
                "filename": file.filename,
                "status": "error",
                "error": str(e)
            })
    
    return {"results": results, "total_processed": len(results)}

# For Vercel deployment
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)