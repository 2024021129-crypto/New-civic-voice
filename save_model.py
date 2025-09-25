"""
Script to save the trained model for deployment
Run this after training your model in the Jupyter notebook
"""
import os
import sys
import pickle
import numpy as np

def save_model_for_deployment(model, class_names, model_path="voice_model.h5", classes_path="classes.pkl"):
    """
    Save the trained model and class names for deployment
    
    Args:
        model: Trained Keras model
        class_names: List of class names
        model_path: Path to save the model
        classes_path: Path to save the class names
    """
    try:
        # Save the model
        model.save(model_path)
        print(f"Model saved to {model_path}")
        
        # Save class names
        with open(classes_path, 'wb') as f:
            pickle.dump(class_names, f)
        print(f"Class names saved to {classes_path}")
        
        # Print model info
        print(f"Model input shape: {model.input_shape}")
        print(f"Model output shape: {model.output_shape}")
        print(f"Number of classes: {len(class_names)}")
        print(f"Classes: {class_names}")
        
        return True
        
    except Exception as e:
        print(f"Error saving model: {str(e)}")
        return False

if __name__ == "__main__":
    print("""
    This script should be run after training your model.
    
    In your Jupyter notebook, after training, add this cell:
    
    # Save model for deployment
    class_names = ['garbage', 'potholes', 'streetlight']  # Your actual class names
    save_model_for_deployment(model, class_names)
    
    Or run this from the notebook:
    exec(open('save_model.py').read())
    """)