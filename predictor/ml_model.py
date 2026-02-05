# predictor/ml_model.py
import os
import joblib
import numpy as np
import pandas as pd
from django.conf import settings

# paths to .pkl files (put them in project root next to manage.py)
MODEL_PATH = os.path.join(settings.BASE_DIR, "rf_delay_model_full_upsample.pkl")
ENCODERS_PATH = os.path.join(settings.BASE_DIR, "encoders_full_upsample.pkl")

# load model + encoders once (when server starts)
model = joblib.load(MODEL_PATH)
encoders = joblib.load(ENCODERS_PATH)

# must match training code
CATEGORICAL_COLS = ["AIRLINE", "ORIGIN_AIRPORT", "DESTINATION_AIRPORT"]
FEATURES = [
    "MONTH",
    "DAY_OF_WEEK",
    "AIRLINE",
    "ORIGIN_AIRPORT",
    "DESTINATION_AIRPORT",
    "SCHEDULED_DEPARTURE",
    "DISTANCE",
]

def preprocess_input(user_data_dict):
    """
    user_data_dict: raw dict from form
    returns: 1-row DataFrame with same columns as training FEATURES
    """
    df = pd.DataFrame([user_data_dict])

    # convert numeric fields
    df["MONTH"] = df["MONTH"].astype(int)
    df["DAY_OF_WEEK"] = df["DAY_OF_WEEK"].astype(int)
    df["SCHEDULED_DEPARTURE"] = df["SCHEDULED_DEPARTURE"].astype(int)
    df["DISTANCE"] = df["DISTANCE"].astype(float)

    # encode categorical
    for col in CATEGORICAL_COLS:
        le = encoders[col]
        val = df.loc[0, col]
        if val in le.classes_:
            df[col] = le.transform([val])
        else:
            # unknown category -> -1
            df[col] = -1

    return df[FEATURES]


def predict_delay(user_data_dict):
    X = preprocess_input(user_data_dict)
    probs = model.predict_proba(X)[0]     # [prob_on_time, prob_delayed]
    label = int(model.predict(X)[0])
    return label, float(probs[0]), float(probs[1])
