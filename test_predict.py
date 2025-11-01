"""
Quick test script to validate model loading and prediction using the same preprocessing used in the Streamlit app.
Run from the `ml to k8s` folder: python test_predict.py
"""
import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.preprocessing import LabelEncoder, StandardScaler


ROOT = Path(__file__).parent
DATA_PATH = ROOT / "Sleep_health_and_lifestyle_dataset.csv"
MODEL_PATH = ROOT / "random_forest_sleep_disorder_model.joblib"


def main():
    if not DATA_PATH.exists():
        print("Dataset not found:", DATA_PATH)
        return
    if not MODEL_PATH.exists():
        print("Model not found:", MODEL_PATH)
        return

    df = pd.read_csv(DATA_PATH, encoding='ascii', delimiter=',')

    categorical_features = ['Gender', 'Occupation', 'BMI Category', 'Blood Pressure']
    numeric_columns = ['Age', 'Sleep Duration', 'Quality of Sleep', 'Physical Activity Level',
                       'Stress Level', 'Heart Rate', 'Daily Steps']

    label_encoders = {}
    for feature in categorical_features:
        le = LabelEncoder()
        le.fit(df[feature].astype(str))
        label_encoders[feature] = le

    target_le = LabelEncoder()
    target_le.fit(df['Sleep Disorder'].astype(str))

    scaler = StandardScaler()
    scaler.fit(df[numeric_columns])

    model = joblib.load(MODEL_PATH)

    # Use the first row as a test sample (raw values)
    sample_raw = df.iloc[0]
    numeric_vals = [sample_raw[c] for c in numeric_columns]
    numeric_scaled = scaler.transform([numeric_vals])[0]
    scaled_map = {col: numeric_scaled[i] for i, col in enumerate(numeric_columns)}

    features = ['Gender', 'Age', 'Occupation', 'Sleep Duration', 'Quality of Sleep',
                'Physical Activity Level', 'Stress Level', 'BMI Category', 'Blood Pressure',
                'Heart Rate', 'Daily Steps']

    row = []
    for f in features:
        if f in categorical_features:
            encoded = int(label_encoders[f].transform([str(sample_raw[f])])[0])
            row.append(encoded)
        elif f in numeric_columns:
            row.append(float(scaled_map[f]))
        else:
            row.append(float(sample_raw[f]))

    X = np.array(row).reshape(1, -1)
    pred = model.predict(X)[0]
    readable = target_le.inverse_transform([int(pred)])[0]

    print("Test sample (first row) prediction:", readable)
    if hasattr(model, 'predict_proba'):
        proba = model.predict_proba(X)
        print("Confidence:", np.max(proba))


if __name__ == '__main__':
    main()
