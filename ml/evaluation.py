"""Evaluate trained ML model."""

import numpy as np
from typing import Dict, Any
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)
from utils.logger import logger


class ModelEvaluator:
    """Evaluate model performance."""

    @staticmethod
    def evaluate(
        model: Any, X_test: np.ndarray, y_test: np.ndarray
    ) -> Dict[str, Any]:
        """Evaluate model on test set.
        
        Args:
            model: Trained model
            X_test: Test features
            y_test: Test labels
            
        Returns:
            Dictionary with evaluation metrics
        """
        try:
            # Get predictions
            y_pred = model.predict(X_test)
            
            # Calculate metrics
            metrics = {
                "accuracy": float(accuracy_score(y_test, y_pred)),
                "precision": float(
                    precision_score(y_test, y_pred, average="weighted", zero_division=0)
                ),
                "recall": float(
                    recall_score(y_test, y_pred, average="weighted", zero_division=0)
                ),
                "f1": float(f1_score(y_test, y_pred, average="weighted", zero_division=0)),
            }
            
            return metrics
        except Exception as e:
            logger.error(f"Error evaluating model: {e}")
            return {}

    @staticmethod
    def get_confusion_matrix(
        model: Any, X_test: np.ndarray, y_test: np.ndarray
    ) -> np.ndarray:
        """Get confusion matrix.
        
        Args:
            model: Trained model
            X_test: Test features
            y_test: Test labels
            
        Returns:
            Confusion matrix
        """
        try:
            y_pred = model.predict(X_test)
            return confusion_matrix(y_test, y_pred)
        except Exception as e:
            logger.error(f"Error getting confusion matrix: {e}")
            return np.array([])

    @staticmethod
    def get_classification_report(
        model: Any, X_test: np.ndarray, y_test: np.ndarray, target_names: list = None
    ) -> str:
        """Get detailed classification report.
        
        Args:
            model: Trained model
            X_test: Test features
            y_test: Test labels
            target_names: Names of target classes
            
        Returns:
            Classification report string
        """
        try:
            y_pred = model.predict(X_test)
            return classification_report(
                y_test, y_pred, target_names=target_names or []
            )
        except Exception as e:
            logger.error(f"Error getting classification report: {e}")
            return ""

    @staticmethod
    def cross_validate(
        model: Any, X: np.ndarray, y: np.ndarray, cv: int = 5
    ) -> Dict[str, float]:
        """Perform cross-validation.
        
        Args:
            model: Model to validate
            X: Feature matrix
            y: Target labels
            cv: Number of cross-validation folds
            
        Returns:
            Dictionary with cross-validation scores
        """
        try:
            from sklearn.model_selection import cross_validate
            
            scoring = ["accuracy", "precision_weighted", "recall_weighted", "f1_weighted"]
            results = cross_validate(model, X, y, cv=cv, scoring=scoring)
            
            cv_scores = {
                "accuracy_mean": float(np.mean(results["test_accuracy"])),
                "accuracy_std": float(np.std(results["test_accuracy"])),
                "precision_mean": float(np.mean(results["test_precision_weighted"])),
                "recall_mean": float(np.mean(results["test_recall_weighted"])),
                "f1_mean": float(np.mean(results["test_f1_weighted"])),
            }
            
            return cv_scores
        except Exception as e:
            logger.error(f"Error in cross-validation: {e}")
            return {}

    @staticmethod
    def print_evaluation_summary(metrics: Dict[str, float]) -> str:
        """Generate evaluation summary.
        
        Args:
            metrics: Dictionary of evaluation metrics
            
        Returns:
            Formatted summary string
        """
        summary = f"""
Model Evaluation Summary:
- Accuracy:  {metrics.get('accuracy', 0):.4f}
- Precision: {metrics.get('precision', 0):.4f}
- Recall:    {metrics.get('recall', 0):.4f}
- F1-Score:  {metrics.get('f1', 0):.4f}
        """.strip()
        
        return summary
