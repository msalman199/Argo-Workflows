#!/usr/bin/env python3
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import argparse
import json
import os

def train_model(data_dir, model_dir):
    """Train a machine learning model"""

    os.makedirs(model_dir, exist_ok=True)

    print(f"Loading data from {data_dir}")
    X_train = np.load(f"{data_dir}/X_train.npy")
    y_train = np.load(f"{data_dir}/y_train.npy")

    print("Training Random Forest model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    model_path = f"{model_dir}/model.pkl"
    joblib.dump(model, model_path)

    train_pred = model.predict(X_train)
    train_accuracy = accuracy_score(y_train, train_pred)

    metrics = {
        "training_accuracy": float(train_accuracy),
        "model_path": model_path,
        "n_estimators": 100
    }

    with open(f"{model_dir}/training_metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)

    print("Model training completed!")
    print(f"Training accuracy: {train_accuracy:.4f}")
    print(f"Model saved to: {model_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="Data directory")
    parser.add_argument("--model", required=True, help="Model output directory")

    args = parser.parse_args()
    train_model(args.data, args.model)
