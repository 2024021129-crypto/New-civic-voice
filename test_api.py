"""
Test script for the Civic Voice Classification API
Run this to test your API locally before deployment
"""

import requests
import json
import os
from pathlib import Path

# Configuration
API_BASE_URL = "http://localhost:8000"  # Local development server
TEST_AUDIO_PATH = "data/voice_dataset/garbage/audio_1.mp3"  # Update this path

def test_health_endpoint():
    """Test the health endpoint"""
    print("🔍 Testing health endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        return False

def test_classes_endpoint():
    """Test the classes endpoint"""
    print("🔍 Testing classes endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/classes")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Classes endpoint: {data}")
            return True
        else:
            print(f"❌ Classes endpoint failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        return False

def test_prediction_endpoint():
    """Test the prediction endpoint with an audio file"""
    print("🔍 Testing prediction endpoint...")
    
    if not os.path.exists(TEST_AUDIO_PATH):
        print(f"❌ Test audio file not found: {TEST_AUDIO_PATH}")
        print("Please update TEST_AUDIO_PATH in this script to point to a valid audio file")
        return False
    
    try:
        with open(TEST_AUDIO_PATH, 'rb') as audio_file:
            files = {'file': audio_file}
            response = requests.post(f"{API_BASE_URL}/predict", files=files)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Prediction successful!")
            print(f"   🎯 Predicted class: {data['predicted_class']}")
            print(f"   📊 Confidence: {data['confidence']:.4f}")
            print(f"   📁 File: {data['audio_info']['filename']}")
            print(f"   ⏱️  Duration: {data['audio_info']['duration_seconds']:.2f}s")
            return True
        else:
            print(f"❌ Prediction failed: {response.status_code}")
            try:
                error_data = response.json()
                print(f"   Error: {error_data.get('detail', 'Unknown error')}")
            except:
                print(f"   Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        return False
    except FileNotFoundError:
        print(f"❌ Audio file not found: {TEST_AUDIO_PATH}")
        return False

def test_root_endpoint():
    """Test the root endpoint"""
    print("🔍 Testing root endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Root endpoint: {data['message']}")
            return True
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Civic Voice Classification API - Test Suite")
    print("=" * 50)
    
    tests = [
        ("Root Endpoint", test_root_endpoint),
        ("Health Check", test_health_endpoint),
        ("Classes Endpoint", test_classes_endpoint),
        ("Prediction Endpoint", test_prediction_endpoint),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 Tests passed: {passed}/{len(tests)}")
    
    if passed == len(tests):
        print("🎉 All tests passed! Your API is ready for deployment.")
    else:
        print("⚠️  Some tests failed. Please check your API setup.")
        print("\nTroubleshooting:")
        print("1. Make sure your FastAPI server is running: uvicorn main:app --reload")
        print("2. Check if the model file exists: voice_model.h5")
        print("3. Verify the test audio file path is correct")
        print("4. Check the console output for detailed error messages")

if __name__ == "__main__":
    main()