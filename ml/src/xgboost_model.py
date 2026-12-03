"""
Sprint 4, Task 2 — XGBoost 4-class classifier for URL threat detection.

Classes:
- Benign
- Phishing (malicious URLs designed to steal credentials)
- Malware (URLs hosting malware/exploits)
- Suspicious (borderline/unknown threat level)

Currently trained as binary (benign vs malicious) with class mapping.

Usage:
    from src.xgboost_model import train_xgboost_model
    from src.preprocessing import prepare_training_data

    X_train, X_test, y_train, y_test = prepare_training_data("data/processed/urls_enriched.csv")
    model, metrics = train_xgboost_model(X_train, X_test, y_train, y_test)
"""

from __future__ import annotations

import logging
from typing import NamedTuple

import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)-8s | %(message)s")
logger = logging.getLogger(__name__)


class XGBMetrics(NamedTuple):
    accuracy: float
    precision: float
    recall: float
    f1: float
    roc_auc: float
    confusion_matrix: list
    feature_importance: dict


def _encode_labels(y_true: np.ndarray) -> tuple[np.ndarray, dict]:
    """Convert string labels to numeric."""
    classes = np.unique(y_true)
    label_map = {cls: idx for idx, cls in enumerate(classes)}
    y_encoded = np.array([label_map[y] for y in y_true])
    return y_encoded, label_map


def train_xgboost_model(X_train, X_test, y_train, y_test, **kwargs) -> tuple:
    """
    Train XGBoost classifier for URL threat detection.

    Args:
        X_train, X_test: Feature matrices
        y_train, y_test: Labels
        **kwargs: Additional XGBoost parameters

    Returns:
        (model, metrics)
    """
    logger.info("Training XGBoost model...")

    # Ensure labels are properly encoded
    if isinstance(y_train, pd.Series):
        y_train_vals = y_train.values
    else:
        y_train_vals = y_train

    if isinstance(y_test, pd.Series):
        y_test_vals = y_test.values
    else:
        y_test_vals = y_test

    y_train_enc, label_map = _encode_labels(y_train_vals)
    y_test_enc = np.array([label_map[y] for y in y_test_vals])

    num_classes = len(np.unique(y_train_enc))

    xgb_params = {
        "objective": "binary:logistic" if num_classes == 2 else "multi:softprob",
        "num_class": num_classes if num_classes > 2 else 1,
        "max_depth": 6,
        "learning_rate": 0.1,
        "n_estimators": 100,
        "subsample": 0.8,
        "colsample_bytree": 0.8,
        "random_state": 42,
        "n_jobs": -1,
        "eval_metric": "logloss",
    }

    xgb_params.update(kwargs)

    model = xgb.XGBClassifier(**xgb_params)

    model.fit(
        X_train,
        y_train_enc,
        eval_set=[(X_test, y_test_enc)],
        verbose=False,
    )

    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)

    accuracy = accuracy_score(y_test_enc, y_pred)
    precision = precision_score(y_test_enc, y_pred, average="weighted", zero_division=0)
    recall = recall_score(y_test_enc, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_test_enc, y_pred, average="weighted", zero_division=0)

    if y_pred_proba.ndim > 1 and y_pred_proba.shape[1] == 2:
        roc_auc = roc_auc_score(y_test_enc, y_pred_proba[:, 1])
    else:
        try:
            roc_auc = roc_auc_score(y_test_enc, y_pred_proba, multi_class="ovr", average="weighted")
        except Exception:
            roc_auc = 0.0

    conf_matrix = confusion_matrix(y_test_enc, y_pred).tolist()

    feature_importance = dict(
        sorted(
            zip(X_train.columns, model.feature_importances_),
            key=lambda x: x[1],
            reverse=True,
        )[:20]
    )

    logger.info("XGBoost Model Performance:")
    logger.info("  Accuracy:  %.4f", accuracy)
    logger.info("  Precision: %.4f", precision)
    logger.info("  Recall:    %.4f", recall)
    logger.info("  F1-Score:  %.4f", f1)
    logger.info("  ROC-AUC:   %.4f", roc_auc)

    logger.info("Top 10 important features:")
    for feat, importance in list(feature_importance.items())[:10]:
        logger.info("  %s: %.4f", feat, importance)

    logger.info("Classification Report:")
    logger.info("\n%s", classification_report(y_test_enc, y_pred))

    metrics = XGBMetrics(
        accuracy=accuracy,
        precision=precision,
        recall=recall,
        f1=f1,
        roc_auc=roc_auc,
        confusion_matrix=conf_matrix,
        feature_importance=feature_importance,
    )

    return model, metrics


if __name__ == "__main__":
    from pathlib import Path

    from src.preprocessing import prepare_training_data

    processed_dir = Path(__file__).resolve().parent.parent / "data" / "processed"
    # Try enriched first, fall back to features
    input_file = processed_dir / "urls_enriched.csv"
    if not input_file.exists():
        input_file = processed_dir / "urls_with_features.csv"

    X_train, X_test, y_train, y_test = prepare_training_data(input_file)
    model, metrics = train_xgboost_model(X_train, X_test, y_train, y_test)

    print("\n" + "=" * 60)
    print("XGBOOST MODEL RESULTS")
    print("=" * 60)
    print(f"Accuracy:  {metrics.accuracy:.4f}")
    print(f"Precision: {metrics.precision:.4f}")
    print(f"Recall:    {metrics.recall:.4f}")
    print(f"F1-Score:  {metrics.f1:.4f}")
    print(f"ROC-AUC:   {metrics.roc_auc:.4f}")
