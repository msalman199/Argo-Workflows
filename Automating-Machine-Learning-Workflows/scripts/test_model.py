#!/usr/bin/env python3
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import argparse
import json
import os

def test_model(data_dir, model_dir, results_dir):
    """Test the trained model and generate evaluation metrics"""

    os.makedirs(results_dir, exist_ok=True)

    print(f"Loading test data from {data_dir}")
    X_test = np.load(f"{data_dir}/X_test.npy")
    y_test = np.load(f"{data_dir}/y_test.npy")

    print(f"Loading model from {model_dir}")
    model = joblib.load(f"{model_dir}/model.pkl")

    print("Making predictions...")
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, output_dict=True, zero_division=0)
    cm = confusion_matrix(y_test, y_pred)

    results = {
        "test_accuracy": float(accuracy),
        "classification_report": report,
        "confusion_matrix": cm.tolist(),
        "predictions": y_pred.tolist(),
        "actual": y_test.tolist()
    }

    with open(f"{results_dir}/test_results.json", "w") as f:
        json.dump(results, f, indent=2)

    print("Model testing completed!")
    print(f"Test accuracy: {accuracy:.4f}")
    print(f"Results saved to: {results_dir}/test_results.json")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="Data directory")
    parser.add_argument("--model", required=True, help="Model directory")
    parser.add_argument("--results", required=True, help="Results output directory")

    args = parser.parse_args()
    test_model(args.data, args.model, args.results)
