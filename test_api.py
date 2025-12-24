"""
Test script to verify the Mental Health Detection API
"""

import requests
import json

# API endpoint
API_URL = 'http://localhost:5000/api/predict'

# Sample questionnaire responses (scale 1-5)
test_responses = {
    'sleep_quality': 4,
    'appetite_change': 3,
    'energy_level': 4,
    'concentration': 3,
    'social_withdrawal': 4,
    'mood_swings': 3,
    'worry_frequency': 5,
    'restlessness': 4,
    'irritability': 3,
    'physical_symptoms': 2,
    'work_performance': 4,
    'relationship_quality': 3,
    'self_esteem': 4,
    'hopelessness': 3,
    'panic_attacks': 2,
    'obsessive_thoughts': 3,
    'fatigue': 5,
    'muscle_tension': 4,
    'breathing_difficulty': 2,
    'heart_palpitations': 3
}

print("="*60)
print("Testing MentalCare AI API")
print("="*60)
print("\nSending test questionnaire responses...")
print(f"API URL: {API_URL}")

try:
    # Send POST request
    response = requests.post(
        API_URL,
        json={'responses': test_responses},
        headers={'Content-Type': 'application/json'}
    )
    
    # Check response
    if response.status_code == 200:
        data = response.json()
        
        print("\n✓ API Request Successful!\n")
        
        # Display SVM Results
        print("="*60)
        print("SVM (Support Vector Machine) Results")
        print("="*60)
        svm = data['predictions']['svm']
        print(f"Severity: {svm['severity']}")
        print(f"Confidence: {svm['confidence']*100:.1f}%")
        print("\nProbabilities:")
        for level, prob in svm['probabilities'].items():
            print(f"  {level.capitalize()}: {prob*100:.1f}%")
        
        # Display Naive Bayes Results
        print("\n" + "="*60)
        print("Naive Bayes Results")
        print("="*60)
        nb = data['predictions']['naive_bayes']
        print(f"Severity: {nb['severity']}")
        print(f"Confidence: {nb['confidence']*100:.1f}%")
        print("\nProbabilities:")
        for level, prob in nb['probabilities'].items():
            print(f"  {level.capitalize()}: {prob*100:.1f}%")
        
        # Display Category Scores
        print("\n" + "="*60)
        print("Category Scores (Scale 1-5)")
        print("="*60)
        scores = data['category_scores']
        print(f"Depression: {scores['depression']}")
        print(f"Anxiety: {scores['anxiety']}")
        print(f"Stress: {scores['stress']}")
        print(f"Overall: {scores['overall']}")
        
        # Display Recommendations
        print("\n" + "="*60)
        print("Recommendations")
        print("="*60)
        for i, rec in enumerate(data['recommendations'], 1):
            print(f"{i}. {rec}")
        
        print("\n" + "="*60)
        print("✓ All tests passed successfully!")
        print("="*60)
        
    else:
        print(f"\n✗ Error: HTTP {response.status_code}")
        print(response.text)
        
except requests.exceptions.ConnectionError:
    print("\n✗ Error: Could not connect to API")
    print("Make sure the Flask server is running at http://localhost:5000")
except Exception as e:
    print(f"\n✗ Error: {str(e)}")
