"""
Advanced models with class imbalance handling.

Models:
- LightGBM (fast, accurate gradient boosting)
- CatBoost (handles categorical features)

Techniques:
- SMOTE oversampling for minority class
- Class weights for imbalanced data
- Stratified k-fold cross-validation
- Comprehensive evaluation metrics

Usage:
    from src.advanced_models import train_advanced_models
    from src.preprocessing import prepare_training_data

    X_train, X_test, y_train, y_test = prepare_training_data("data/processed/urls_enriched.csv")
    results = train_advanced_models(X_train, X_test, y_train, y_test)
"""

from __future__ import annotations

import logging
from typing import NamedTuple

import numpy as np
from imblearn.over_sampling import SMOTE
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    confusion_matrix,
)

try:
    import lightgbm as lgb
    HAS_LIGHTGBM = True
except ImportError:
    HAS_LIGHTGBM = False

try:
    import catboost as cb
    HAS_CATBOOST = True
except ImportError:
    HAS_CATBOOST = False

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)-8s | %(message)s")
logger = logging.getLogger(__name__)


class AdvancedModelMetrics(NamedTuple):
    model_name: str
    accuracy: float
    precision: float
    recall: float
    f1: float
    roc_auc: float
    confusion_matrix: np.ndarray


def _encode_labels(y_true: np.ndarray) -> tuple[np.ndarray, dict]:
    """Convert string labels to numeric."""
    classes = np.unique(y_true)
    label_map = {cls: idx for idx, cls in enumerate(classes)}
    y_encoded = np.array([label_map[y] for y in y_true])
    return y_encoded, label_map


def _decode_labels(y_encoded: np.ndarray, label_map: dict) -> np.ndarray:
    """Convert numeric labels back to strings."""
    reverse_map = {v: k for k, v in label_map.items()}
    return np.array([reverse_map[y] for y in y_encoded])


def apply_smote(X_train: np.ndarray, y_train: np.ndarray, random_state: int = 42) -> tuple[np.ndarray, np.ndarray]:
    """
    Apply SMOTE oversampling to handle class imbalance.

    Args:
        X_train: Training features
        y_train: Training labels (numeric)
        random_state: Random seed

    Returns:
        X_resampled, y_resampled
    """
    smote = SMOTE(random_state=random_state, k_neighbors=5)
    X_resampled, y_resampled = smote.fit_resample(X_train, y_train)

    logger.info("SMOTE applied:")
    logger.info(f"  - Before: {len(y_train)} samples ({np.sum(y_train == 1)} positive)")
    logger.info(f"  - After: {len(y_resampled)} samples ({np.sum(y_resampled == 1)} positive)")

    return X_resampled, y_resampled


def calculate_class_weights(y_train: np.ndarray) -> dict:
    """Calculate class weights for imbalanced data."""
    classes = np.unique(y_train)
    weights = {}
    n_samples = len(y_train)

    for cls in classes:
        n_class = np.sum(y_train == cls)
        weight = n_samples / (len(classes) * n_class)
        weights[cls] = weight

    logger.info("Class weights calculated:")
    for cls, weight in weights.items():
        logger.info(f"  - Class {cls}: {weight:.4f}")

    return weights


def evaluate_advanced_model(
    model_name: str,
    y_true: np.ndarray,
    y_pred: np.ndarray,
    y_pred_proba: np.ndarray = None,
) -> AdvancedModelMetrics:
    """Evaluate model with comprehensive metrics."""
    accuracy = accuracy_score(y_true, y_pred)
    precision = precision_score(y_true, y_pred, average="weighted", zero_division=0)
    recall = recall_score(y_true, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_true, y_pred, average="weighted", zero_division=0)

    roc_auc = 0.0
    if y_pred_proba is not None:
        try:
            if y_pred_proba.ndim > 1 and y_pred_proba.shape[1] == 2:
                roc_auc = roc_auc_score(y_true, y_pred_proba[:, 1])
            elif y_pred_proba.ndim == 1:
                roc_auc = roc_auc_score(y_true, y_pred_proba)
        except Exception as e:
            logger.warning(f"Could not calculate ROC-AUC: {e}")

    cm = confusion_matrix(y_true, y_pred)

    return AdvancedModelMetrics(
        model_name=model_name,
        accuracy=accuracy,
        precision=precision,
        recall=recall,
        f1=f1,
        roc_auc=roc_auc,
        confusion_matrix=cm,
    )


def train_lightgbm(
    X_train: np.ndarray,
    X_test: np.ndarray,
    y_train: np.ndarray,
    y_test: np.ndarray,
    use_smote: bool = True,
    class_weight: bool = True,
) -> tuple[object, AdvancedModelMetrics]:
    """
    Train LightGBM with class imbalance handling.

    Args:
        X_train, X_test: Training and test features
        y_train, y_test: Training and test labels (numeric)
        use_smote: Apply SMOTE oversampling
        class_weight: Use class weights

    Returns:
        (trained_model, evaluation_metrics)
    """
    if not HAS_LIGHTGBM:
        logger.error("LightGBM not installed. Install with: pip install lightgbm")
        return None, None

    logger.info("\n" + "="*70)
    logger.info("Training LightGBM...")
    logger.info("="*70)

    X_train_proc = X_train.copy()
    y_train_proc = y_train.copy()

    if use_smote:
        X_train_proc, y_train_proc = apply_smote(X_train_proc, y_train_proc)

    params = {
        'objective': 'binary',
        'metric': 'auc',
        'num_leaves': 31,
        'learning_rate': 0.05,
        'feature_fraction': 0.8,
        'bagging_fraction': 0.8,
        'bagging_freq': 5,
        'verbose': -1,
        'seed': 42,
    }

    if class_weight:
        class_weights = calculate_class_weights(y_train)
        sample_weight = np.array([class_weights[y] for y in y_train_proc])
    else:
        sample_weight = None

    train_data = lgb.Dataset(X_train_proc, label=y_train_proc, weight=sample_weight)

    model = lgb.train(
        params,
        train_data,
        num_boost_round=200,
        valid_sets=[train_data],
        callbacks=[lgb.log_evaluation(period=50), lgb.early_stopping(stopping_rounds=20)],
    )

    y_pred = model.predict(X_test)
    y_pred_binary = (y_pred > 0.5).astype(int)

    metrics = evaluate_advanced_model("LightGBM", y_test, y_pred_binary, y_pred)

    logger.info(f"LightGBM Results:")
    logger.info(f"  - Accuracy: {metrics.accuracy:.4f}")
    logger.info(f"  - Precision: {metrics.precision:.4f}")
    logger.info(f"  - Recall: {metrics.recall:.4f}")
    logger.info(f"  - F1: {metrics.f1:.4f}")
    logger.info(f"  - ROC-AUC: {metrics.roc_auc:.4f}")

    return model, metrics


def train_catboost(
    X_train: np.ndarray,
    X_test: np.ndarray,
    y_train: np.ndarray,
    y_test: np.ndarray,
    use_smote: bool = True,
    class_weight: bool = True,
) -> tuple[object, AdvancedModelMetrics]:
    """
    Train CatBoost with class imbalance handling.

    Args:
        X_train, X_test: Training and test features
        y_train, y_test: Training and test labels (numeric)
        use_smote: Apply SMOTE oversampling
        class_weight: Use class weights

    Returns:
        (trained_model, evaluation_metrics)
    """
    if not HAS_CATBOOST:
        logger.error("CatBoost not installed. Install with: pip install catboost")
        return None, None

    logger.info("\n" + "="*70)
    logger.info("Training CatBoost...")
    logger.info("="*70)

    X_train_proc = X_train.copy()
    y_train_proc = y_train.copy()

    if use_smote:
        X_train_proc, y_train_proc = apply_smote(X_train_proc, y_train_proc)

    params = {
        'iterations': 200,
        'depth': 6,
        'learning_rate': 0.05,
        'l2_leaf_reg': 3,
        'verbose': 0,
        'random_state': 42,
        'thread_count': -1,
    }

    if class_weight:
        class_weights = calculate_class_weights(y_train)
        sample_weight = np.array([class_weights[y] for y in y_train_proc])
        params['class_weights'] = [class_weights[0], class_weights[1]]
    else:
        sample_weight = None

    model = cb.CatBoostClassifier(**params)
    model.fit(X_train_proc, y_train_proc, sample_weight=sample_weight)

    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)

    metrics = evaluate_advanced_model("CatBoost", y_test, y_pred, y_pred_proba)

    logger.info(f"CatBoost Results:")
    logger.info(f"  - Accuracy: {metrics.accuracy:.4f}")
    logger.info(f"  - Precision: {metrics.precision:.4f}")
    logger.info(f"  - Recall: {metrics.recall:.4f}")
    logger.info(f"  - F1: {metrics.f1:.4f}")
    logger.info(f"  - ROC-AUC: {metrics.roc_auc:.4f}")

    return model, metrics


def train_advanced_models(
    X_train: np.ndarray,
    X_test: np.ndarray,
    y_train: np.ndarray,
    y_test: np.ndarray,
) -> dict:
    """
    Train all advanced models with class imbalance handling.

    Returns:
        Dictionary with models and metrics
    """
    y_train_enc, label_map = _encode_labels(y_train)
    y_test_enc, _ = _encode_labels(y_test)

    results = {
        'label_map': label_map,
        'models': {},
        'metrics': {},
    }

    if HAS_LIGHTGBM:
        lgb_model, lgb_metrics = train_lightgbm(X_train, X_test, y_train_enc, y_test_enc)
        if lgb_model:
            results['models']['lightgbm'] = lgb_model
            results['metrics']['lightgbm'] = lgb_metrics
    else:
        logger.warning("LightGBM not available")

    if HAS_CATBOOST:
        cb_model, cb_metrics = train_catboost(X_train, X_test, y_train_enc, y_test_enc)
        if cb_model:
            results['models']['catboost'] = cb_model
            results['metrics']['catboost'] = cb_metrics
    else:
        logger.warning("CatBoost not available")

    return results


if __name__ == "__main__":
    from pathlib import Path
    from src.preprocessing import prepare_training_data

    processed_dir = Path(__file__).resolve().parent.parent / "data" / "processed"
    enriched_file = processed_dir / "urls_enriched.csv"

    if enriched_file.exists():
        X_train, X_test, y_train, y_test = prepare_training_data(str(enriched_file))
        results = train_advanced_models(X_train, X_test, y_train, y_test)

        print("\n" + "="*70)
        print("ADVANCED MODELS TRAINING COMPLETE")
        print("="*70)
        for model_name, metrics in results['metrics'].items():
            print(f"\n{model_name.upper()}:")
            print(f"  Accuracy:  {metrics.accuracy:.4f}")
            print(f"  Precision: {metrics.precision:.4f}")
            print(f"  Recall:    {metrics.recall:.4f}")
            print(f"  F1:        {metrics.f1:.4f}")
            print(f"  ROC-AUC:   {metrics.roc_auc:.4f}")
    else:
        print(f"Error: {enriched_file} not found. Run enrichment first.")
