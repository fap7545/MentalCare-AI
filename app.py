"""
Flask API for Mental Health Detection System.
Provides endpoints for ML predictions using SVM and Naive Bayes.
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import sys

from ml_models import ModelEnsemble
from data_processor import DataProcessor

app = Flask(__name__, static_url_path='', static_folder='.')
CORS(app)  # Enable CORS for frontend communication

# Initialize components
model_ensemble = ModelEnsemble()
data_processor = DataProcessor()

# Model file paths
SVM_MODEL_PATH = 'svm_model.joblib'
NB_MODEL_PATH = 'nb_model.joblib'

# Train models on startup if not already trained
def initialize_models():
    """Initialize and train models if needed."""
    print("Initializing models...")
    
    # Try to load existing models
    if model_ensemble.load_all(SVM_MODEL_PATH, NB_MODEL_PATH):
        print("[OK] Models loaded from disk")
        return
    
    # Generate training data and train models
    print("Training new models...")
    X, y = data_processor.generate_sample_dataset(n_samples=1000)
    metrics = model_ensemble.train_all(X, y)
    
    print(f"[OK] SVM trained - Accuracy: {metrics['svm']['val_accuracy']:.2%}")
    print(f"[OK] Naive Bayes trained - Accuracy: {metrics['naive_bayes']['val_accuracy']:.2%}")
    
    # Save models
    model_ensemble.save_all(SVM_MODEL_PATH, NB_MODEL_PATH)
    print("[OK] Models saved to disk")

@app.route('/')
def home():
    """Serve the frontend application."""
    return send_from_directory('.', 'index.html')

@app.route('/api/health')
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'models_loaded': model_ensemble.svm.is_trained and model_ensemble.naive_bayes.is_trained
    })

@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Predict mental health status from questionnaire responses.
    
    Expected JSON format:
    {
        "responses": {
            "sleep_quality": 3,
            "appetite_change": 2,
            ...
        }
    }
    """
    try:
        # Get request data
        data = request.get_json()
        
        if not data or 'responses' not in data:
            return jsonify({
                'error': 'Missing responses in request body'
            }), 400
        
        responses = data['responses']
        
        # Validate responses
        if not data_processor.validate_responses(responses):
            return jsonify({
                'error': 'Invalid responses format or values'
            }), 400
        
        # Extract features
        features = data_processor.extract_features(responses)
        
        # Get predictions from both models
        predictions = model_ensemble.predict_all(features)
        
        # Calculate category scores
        category_scores = data_processor.calculate_category_scores(responses)
        
        # Format response
        result = {
            'success': True,
            'predictions': {
                'svm': {
                    'severity': data_processor.get_severity_label(predictions['svm']['prediction']),
                    'severity_code': predictions['svm']['prediction'],
                    'confidence': predictions['svm']['confidence'],
                    'probabilities': {
                        'normal': predictions['svm']['probabilities'][0],
                        'mild': predictions['svm']['probabilities'][1],
                        'moderate': predictions['svm']['probabilities'][2],
                        'severe': predictions['svm']['probabilities'][3]
                    }
                },
                'naive_bayes': {
                    'severity': data_processor.get_severity_label(predictions['naive_bayes']['prediction']),
                    'severity_code': predictions['naive_bayes']['prediction'],
                    'confidence': predictions['naive_bayes']['confidence'],
                    'probabilities': {
                        'normal': predictions['naive_bayes']['probabilities'][0],
                        'mild': predictions['naive_bayes']['probabilities'][1],
                        'moderate': predictions['naive_bayes']['probabilities'][2],
                        'severe': predictions['naive_bayes']['probabilities'][3]
                    }
                }
            },
            'category_scores': {
                'depression': round(category_scores['depression'], 2),
                'anxiety': round(category_scores['anxiety'], 2),
                'stress': round(category_scores['stress'], 2),
                'overall': round(category_scores['overall'], 2)
            },
            'recommendations': generate_recommendations(
                predictions['svm']['prediction'],
                category_scores
            )
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({
            'error': f'Prediction failed: {str(e)}'
        }), 500

@app.route('/api/train', methods=['POST'])
def train_models():
    """Retrain models with new data."""
    try:
        # Generate new training data
        X, y = data_processor.generate_sample_dataset(n_samples=1000)
        
        # Train models
        metrics = model_ensemble.train_all(X, y)
        
        # Save models
        model_ensemble.save_all(SVM_MODEL_PATH, NB_MODEL_PATH)
        
        return jsonify({
            'success': True,
            'message': 'Models retrained successfully',
            'metrics': metrics
        })
    
    except Exception as e:
        return jsonify({
            'error': f'Training failed: {str(e)}'
        }), 500

def generate_recommendations(severity_code: int, category_scores: dict) -> list:
    """
    Generate personalized recommendations based on prediction.
    
    Args:
        severity_code: Predicted severity (0-3)
        category_scores: Scores for different categories
        
    Returns:
        List of recommendation strings
    """
    recommendations = []
    
    # General recommendations based on severity
    if severity_code == 0:
        recommendations.append("Your mental health appears to be in good condition. Keep maintaining healthy habits!")
        recommendations.append("Continue regular exercise and maintain social connections.")
    elif severity_code == 1:
        recommendations.append("Consider incorporating stress-reduction techniques into your daily routine.")
        recommendations.append("Ensure you're getting adequate sleep (7-9 hours per night).")
        recommendations.append("Talk to friends or family about how you're feeling.")
    elif severity_code == 2:
        recommendations.append("We recommend speaking with a mental health professional for guidance.")
        recommendations.append("Practice mindfulness or meditation regularly.")
        recommendations.append("Maintain a consistent sleep schedule and healthy diet.")
        recommendations.append("Consider joining a support group.")
    else:  # severity_code == 3
        recommendations.append("Please seek professional help from a licensed therapist or counselor.")
        recommendations.append("Contact a mental health hotline if you need immediate support.")
        recommendations.append("Reach out to trusted friends or family members.")
        recommendations.append("Remember: seeking help is a sign of strength, not weakness.")
    
    # Category-specific recommendations
    if category_scores['depression'] > 3.5:
        recommendations.append("Focus on activities that bring you joy and purpose.")
    
    if category_scores['anxiety'] > 3.5:
        recommendations.append("Practice deep breathing exercises when feeling anxious.")
    
    if category_scores['stress'] > 3.5:
        recommendations.append("Identify and address sources of stress in your life.")
    
    return recommendations

if __name__ == '__main__':
    # Initialize models before starting server
    initialize_models()
    
    # Start Flask server
    print("\n" + "="*50)
    print("Mental Health Detection API Server")
    print("="*50)
    print("Server running on http://localhost:5000")
    print("Press Ctrl+C to stop\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
