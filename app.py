import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.preprocessing import LabelEncoder, StandardScaler


ROOT = Path(__file__).parent
DATA_PATH = ROOT / "Sleep_health_and_lifestyle_dataset.csv"
MODEL_PATH = ROOT / "random_forest_sleep_disorder_model.joblib"


@st.cache_data(show_spinner=False)
def load_data(path):
    df = pd.read_csv(path, encoding='ascii', delimiter=',')
    return df


@st.cache_data(show_spinner=False)
def build_preprocessors(df):
    # Lists taken from the notebook
    categorical_features = ['Gender', 'Occupation', 'BMI Category', 'Blood Pressure']
    numeric_columns = ['Age', 'Sleep Duration', 'Quality of Sleep', 'Physical Activity Level',
                       'Stress Level', 'Heart Rate', 'Daily Steps']

    label_encoders = {}
    categories = {}
    for feature in categorical_features:
        le = LabelEncoder()
        # ensure string type to avoid issues
        le.fit(df[feature].astype(str))
        label_encoders[feature] = le
        categories[feature] = list(le.classes_)

    # Target encoder (to decode predictions)
    target_le = LabelEncoder()
    target_le.fit(df['Sleep Disorder'].astype(str))

    scaler = StandardScaler()
    scaler.fit(df[numeric_columns])

    return {
        'categorical_features': categorical_features,
        'numeric_columns': numeric_columns,
        'label_encoders': label_encoders,
        'categories': categories,
        'scaler': scaler,
        'target_le': target_le,
    }


def main():
    st.set_page_config(page_title="Sleep Disorder Predictor", layout="wide")
    st.title("🛌 Sleep Disorder Predictor")

    st.markdown("Provide values for the features below and click Predict to get a model estimate.")

    if not DATA_PATH.exists() or not MODEL_PATH.exists():
        st.error("Missing required files. Make sure `Sleep_health_and_lifestyle_dataset.csv` and `random_forest_sleep_disorder_model.joblib` are present in the app folder.")
        st.stop()

    df = load_data(DATA_PATH)
    prep = build_preprocessors(df)

    categorical_features = prep['categorical_features']
    numeric_columns = prep['numeric_columns']
    label_encoders = prep['label_encoders']
    categories = prep['categories']
    scaler = prep['scaler']
    target_le = prep['target_le']

    # Sidebar inputs
    st.sidebar.header("Input features")

    user_input = {}

    # Categorical inputs from dataset unique values
    for cat in categorical_features:
        opts = categories[cat]
        user_input[cat] = st.sidebar.selectbox(cat, options=opts, index=0)

    # Numeric inputs: use original dataframe stats to set ranges
    for num in numeric_columns:
        col = df[num]
        min_v = float(col.min())
        max_v = float(col.max())
        mean_v = float(col.median())
        # Use number_input for free entry with defaults
        if col.dtype == 'int64':
            user_input[num] = st.sidebar.number_input(num, min_value=min_v, max_value=max_v, value=mean_v)
        else:
            user_input[num] = st.sidebar.slider(num, min_value=min_v, max_value=max_v, value=mean_v)

    # Load model
    model = joblib.load(MODEL_PATH)

    if st.sidebar.button("Predict"):
        # Build feature vector in same order as notebook
        features = ['Gender', 'Age', 'Occupation', 'Sleep Duration', 'Quality of Sleep',
                    'Physical Activity Level', 'Stress Level', 'BMI Category', 'Blood Pressure',
                    'Heart Rate', 'Daily Steps']

        # Prepare numeric array for scaler
        numeric_vals = [user_input[c] for c in numeric_columns]
        numeric_scaled = scaler.transform([numeric_vals])[0]

        # Map numeric column to its scaled value for quick lookup
        scaled_map = {col: numeric_scaled[i] for i, col in enumerate(numeric_columns)}

        row = []
        for f in features:
            if f in categorical_features:
                val = user_input[f]
                encoded = int(label_encoders[f].transform([str(val)])[0])
                row.append(encoded)
            elif f in numeric_columns:
                row.append(float(scaled_map[f]))
            else:
                # fallback
                row.append(float(user_input.get(f, 0)))

        X = np.array(row).reshape(1, -1)

        pred = model.predict(X)[0]
        # Try probability if available
        prob = None
        if hasattr(model, 'predict_proba'):
            proba = model.predict_proba(X)
            prob = float(np.max(proba))

        readable = target_le.inverse_transform([int(pred)])[0]

        st.subheader("Prediction")
        st.write(f"Predicted label: **{readable}**")
        if prob is not None:
            st.write(f"Confidence: **{prob:.2f}**")

        # Show input summary
        st.subheader("Input values")
        st.json(user_input)


if __name__ == '__main__':
    main()
