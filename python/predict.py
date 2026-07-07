import joblib
import pandas as pd
import numpy as np

print("\n========================================")
print("DYSLEXAID PREDICTION")
print("========================================")

# ==========================================
# LOAD MODEL
# ==========================================

print("\nLoading Model...")

model = joblib.load("models/best_model.pkl")
scaler = joblib.load("models/scaler.pkl")

print("Model Loaded")

# ==========================================
# LOAD SAMPLE
# ==========================================

sample = pd.read_csv("sample_prediction.csv")

print("\nSample Loaded")

# ==========================================
# SCALE
# ==========================================

sample_scaled = scaler.transform(sample)

# ==========================================
# PREDICT
# ==========================================

prediction = model.predict(sample_scaled)

# ==========================================
# CONFIDENCE
# ==========================================

if hasattr(model,"predict_proba"):

    probability = model.predict_proba(sample_scaled)

    confidence = np.max(probability)*100

else:

    confidence = None

# ==========================================
# LABEL
# ==========================================

label = prediction[0]

print("\n========================================")

print("Prediction")

print("----------------------------------------")

print(label)

if confidence is not None:

    print(f"\nConfidence : {confidence:.2f}%")

print("========================================")