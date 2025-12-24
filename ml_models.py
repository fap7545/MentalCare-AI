"""
Machine Learning models for mental health detection.
Implements SVM and Naive Bayes classifiers.
"""

import numpy as np
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
from typing import Tuple, Dict
import os

class SVMClassifier:
    """Support Vector Machine classifier for mental health detection."""
    
    def __init__(self):
        """Initialize SVM classifier with preprocessing."""
        self.model = SVC(kernel='rbf', probability=True, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X: np.ndarray, y: np.ndarray) -> Dict[str, float]:
        """
        Train the SVM model.
        
        Args:
            X: Training features
            y: Training labels
            
        Returns:
            Dictionary with training metrics
        """
        # Split data for validation
        X_train, X_val, y_train, y_val = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_val_scaled = self.scaler.transform(X_val)
        
        # Train model
        self.model.fit(X_train_scaled, y_train)
        self.is_trained = True
        
        # Calculate metrics
        train_pred = self.model.predict(X_train_scaled)
        val_pred = self.model.predict(X_val_scaled)
        
        metrics = {
            'train_accuracy': accuracy_score(y_train, train_pred),
            'val_accuracy': accuracy_score(y_val, val_pred),
            'model_type': 'SVM'
        }
        
        return metrics
    
    def predict(self, X: np.ndarray) -> Tuple[int, np.ndarray]:
        """
        Make prediction on new data.
        
        Args:
            X: Feature array
            
        Returns:
            Tuple of (prediction, confidence_scores)
        """
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        # Scale features
        X_scaled = self.scaler.transform(X)
        
        # Get prediction and probabilities
        prediction = self.model.predict(X_scaled)[0]
        probabilities = self.model.predict_proba(X_scaled)[0]
        
        return int(prediction), probabilities
    
    def save(self, filepath: str):
        """Save model to disk."""
        if not self.is_trained:
            raise ValueError("Cannot save untrained model")
        
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler
        }, filepath)
    
    def load(self, filepath: str):
        """Load model from disk."""
        if os.path.exists(filepath):
            data = joblib.load(filepath)
            self.model = data['model']
            self.scaler = data['scaler']
            self.is_trained = True
            return True
        return False


class NaiveBayesClassifier:
    """Naive Bayes classifier for mental health detection."""
    
    def __init__(self):
        """Initialize Naive Bayes classifier with preprocessing."""
        self.model = GaussianNB()
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def train(self, X: np.ndarray, y: np.ndarray) -> Dict[str, float]:
        """
        Train the Naive Bayes model.
        
        Args:
            X: Training features
            y: Training labels
            
        Returns:
            Dictionary with training metrics
        """
        # Split data for validation
        X_train, X_val, y_train, y_val = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_val_scaled = self.scaler.transform(X_val)
        
        # Train model
        self.model.fit(X_train_scaled, y_train)
        self.is_trained = True
        
        # Calculate metrics
        train_pred = self.model.predict(X_train_scaled)
        val_pred = self.model.predict(X_val_scaled)
        
        metrics = {
            'train_accuracy': accuracy_score(y_train, train_pred),
            'val_accuracy': accuracy_score(y_val, val_pred),
            'model_type': 'Naive Bayes'
        }
        
        return metrics
    
    def predict(self, X: np.ndarray) -> Tuple[int, np.ndarray]:
        """
        Make prediction on new data.
        
        Args:
            X: Feature array
            
        Returns:
            Tuple of (prediction, confidence_scores)
        """
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        # Scale features
        X_scaled = self.scaler.transform(X)
        
        # Get prediction and probabilities
        prediction = self.model.predict(X_scaled)[0]
        probabilities = self.model.predict_proba(X_scaled)[0]
        
        return int(prediction), probabilities
    
    def save(self, filepath: str):
        """Save model to disk."""
        if not self.is_trained:
            raise ValueError("Cannot save untrained model")
        
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler
        }, filepath)
    
    def load(self, filepath: str):
        """Load model from disk."""
        if os.path.exists(filepath):
            data = joblib.load(filepath)
            self.model = data['model']
            self.scaler = data['scaler']
            self.is_trained = True
            return True
        return False


class ModelEnsemble:
    """Ensemble of SVM and Naive Bayes for comparison."""
    
    def __init__(self):
        """Initialize both models."""
        self.svm = SVMClassifier()
        self.naive_bayes = NaiveBayesClassifier()
    
    def train_all(self, X: np.ndarray, y: np.ndarray) -> Dict[str, Dict]:
        """
        Train both models.
        
        Args:
            X: Training features
            y: Training labels
            
        Returns:
            Dictionary with metrics for both models
        """
        svm_metrics = self.svm.train(X, y)
        nb_metrics = self.naive_bayes.train(X, y)
        
        return {
            'svm': svm_metrics,
            'naive_bayes': nb_metrics
        }
    
    def predict_all(self, X: np.ndarray) -> Dict[str, Dict]:
        """
        Get predictions from both models.
        
        Args:
            X: Feature array
            
        Returns:
            Dictionary with predictions from both models
        """
        svm_pred, svm_proba = self.svm.predict(X)
        nb_pred, nb_proba = self.naive_bayes.predict(X)
        
        return {
            'svm': {
                'prediction': svm_pred,
                'probabilities': svm_proba.tolist(),
                'confidence': float(np.max(svm_proba))
            },
            'naive_bayes': {
                'prediction': nb_pred,
                'probabilities': nb_proba.tolist(),
                'confidence': float(np.max(nb_proba))
            }
        }
    
    def save_all(self, svm_path: str, nb_path: str):
        """Save both models."""
        self.svm.save(svm_path)
        self.naive_bayes.save(nb_path)
    
    def load_all(self, svm_path: str, nb_path: str) -> bool:
        """Load both models."""
        svm_loaded = self.svm.load(svm_path)
        nb_loaded = self.naive_bayes.load(nb_path)
        return svm_loaded and nb_loaded
