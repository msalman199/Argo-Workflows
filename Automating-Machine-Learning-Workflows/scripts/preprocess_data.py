#!/usr/bin/env python3
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import os
import argparse

def preprocess_data(input_file, output_dir):
    """Preprocess the input data and save train/test splits"""

    os.makedirs(output_dir, exist_ok=True)

    print(f"Loading data from {input_file}")
    df = pd.read_csv(input_file)

    X = df.drop("target", axis=1)
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    np.save(f"{output_dir}/X_train.npy", X_train_scaled)
    np.save(f"{output_dir}/X_test.npy", X_test_scaled)
    np.save(f"{output_dir}/y_train.npy", y_train.to_numpy())
    np.save(f"{output_dir}/y_test.npy", y_test.to_numpy())

    joblib.dump(scaler, f"{output_dir}/scaler.pkl")

    print(f"Preprocessing completed. Files saved to {output_dir}")
    print(f"Training samples: {len(X_train)}")
    print(f"Testing samples: {len(X_test)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input CSV file")
    parser.add_argument("--output", required=True, help="Output directory")

    args = parser.parse_args()
    preprocess_data(args.input, args.output)
