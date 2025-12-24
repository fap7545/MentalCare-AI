"""
Data processing utilities for mental health detection system.
Handles questionnaire data preprocessing and feature extraction.
"""

import numpy as np
import pandas as pd
from typing import List, Dict, Tuple

class DataProcessor:
    """Processes questionnaire responses for ML model input."""
    
    def __init__(self):
        """Initialize the data processor."""
        self.feature_names = [
            'sleep_quality', 'appetite_change', 'energy_level', 
            'concentration', 'social_withdrawal', 'mood_swings',
            'worry_frequency', 'restlessness', 'irritability',
            'physical_symptoms', 'work_performance', 'relationship_quality',
            'self_esteem', 'hopelessness', 'panic_attacks',
            'obsessive_thoughts', 'fatigue', 'muscle_tension',
            'breathing_difficulty', 'heart_palpitations'
        ]
    
    def validate_responses(self, responses: Dict[str, int]) -> bool:
        """
        Validate questionnaire responses.
        
        Args:
            responses: Dictionary of question responses (1-5 scale)
            
        Returns:
            True if valid, False otherwise
        """
        if not responses or not isinstance(responses, dict):
            return False
        
        # Check if all required features are present
        for feature in self.feature_names:
            if feature not in responses:
                return False
            
            # Validate response range (1-5)
            if not isinstance(responses[feature], (int, float)):
                return False
            if responses[feature] < 0 or responses[feature] > 5:
                return False
        
        return True
    
    def extract_features(self, responses: Dict[str, int]) -> np.ndarray:
        """
        Extract features from questionnaire responses.
        
        Args:
            responses: Dictionary of question responses
            
        Returns:
            Numpy array of features
        """
        features = []
        for feature_name in self.feature_names:
            features.append(responses[feature_name])
        
        return np.array(features).reshape(1, -1)
    
    def generate_sample_dataset(self, n_samples: int = 1000) -> Tuple[np.ndarray, np.ndarray]:
        """
        Generate synthetic training dataset for mental health detection.
        
        Args:
            n_samples: Number of samples to generate
            
        Returns:
            Tuple of (features, labels)
        """
        np.random.seed(42)
        
        # Generate features (20 questions, scale 0-5)
        X = np.random.randint(0, 6, size=(n_samples, len(self.feature_names)))
        
        # Generate labels based on feature patterns
        # 0: Normal, 1: Mild, 2: Moderate, 3: Severe
        labels = []
        
        for sample in X:
            avg_score = np.mean(sample)
            
            # Add some noise for realistic distribution
            noise = np.random.normal(0, 0.3)
            score = avg_score + noise
            
            if score < 2.0:
                labels.append(0)  # Normal
            elif score < 3.0:
                labels.append(1)  # Mild
            elif score < 4.0:
                labels.append(2)  # Moderate
            else:
                labels.append(3)  # Severe
        
        y = np.array(labels)
        
        return X, y
    
    def get_severity_label(self, prediction: int) -> str:
        """
        Convert numeric prediction to severity label.
        
        Args:
            prediction: Numeric prediction (0-3)
            
        Returns:
            Severity label string
        """
        severity_map = {
            0: "Normal",
            1: "Mild",
            2: "Moderate",
            3: "Severe"
        }
        return severity_map.get(prediction, "Unknown")
    
    def calculate_category_scores(self, responses: Dict[str, int]) -> Dict[str, float]:
        """
        Calculate scores for different mental health categories.
        
        Args:
            responses: Dictionary of question responses
            
        Returns:
            Dictionary with category scores
        """
        # Depression indicators
        depression_features = ['sleep_quality', 'appetite_change', 'energy_level', 
                              'concentration', 'hopelessness', 'self_esteem', 'fatigue']
        
        # Anxiety indicators
        anxiety_features = ['worry_frequency', 'restlessness', 'panic_attacks',
                           'breathing_difficulty', 'heart_palpitations', 'muscle_tension']
        
        # Stress indicators
        stress_features = ['irritability', 'physical_symptoms', 'work_performance',
                          'mood_swings', 'social_withdrawal', 'obsessive_thoughts']
        
        scores = {}
        
        # Calculate depression score
        depression_scores = [responses.get(f, 3) for f in depression_features]
        scores['depression'] = np.mean(depression_scores)
        
        # Calculate anxiety score
        anxiety_scores = [responses.get(f, 3) for f in anxiety_features]
        scores['anxiety'] = np.mean(anxiety_scores)
        
        # Calculate stress score
        stress_scores = [responses.get(f, 3) for f in stress_features]
        scores['stress'] = np.mean(stress_scores)
        
        # Overall mental health score
        scores['overall'] = np.mean(list(responses.values()))
        
        return scores
