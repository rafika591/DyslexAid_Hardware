import os
import pandas as pd
import numpy as np
import time
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)
from sklearn.preprocessing import StandardScaler

import matplotlib.pyplot as plt
import seaborn as sns

# =========================================
# CREATE FOLDERS
# =========================================

os.makedirs("models", exist_ok=True)
os.makedirs("plots", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# =========================================
# LOAD DATASET
# =========================================

print("\nLoading Dataset...")

df = pd.read_csv("labels/labeled_dataset.csv")

print("Shape:", df.shape)

# =========================================
# DROP NON-ML COLUMNS
# =========================================

drop_cols = [
    "User_ID",
    "Target_Text",
    "Speech_Text",
    "Handwriting_Text",
    "Severity",
    "Timestamp"
]

df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)

# =========================================
# SPLIT FEATURES & LABEL
# =========================================

X = df.drop(columns=["Label"])
y = df["Label"]

feature_names = X.columns

# =========================================
# TRAIN TEST SPLIT
# =========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# =========================================
# SCALING
# =========================================

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

joblib.dump(scaler, "models/scaler.pkl")

# =========================================
# MODEL
# =========================================

print("\nTraining Random Forest...")

start_time = time.time()

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=15,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced"
)

model.fit(X_train, y_train)

train_time = time.time() - start_time

# =========================================
# PREDICTION
# =========================================

y_pred = model.predict(X_test)

# =========================================
# METRICS
# =========================================

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average="weighted")
recall = recall_score(y_test, y_pred, average="weighted")
f1 = f1_score(y_test, y_pred, average="weighted")

print("\n========== MODEL PERFORMANCE ==========")
print(f"Accuracy  : {accuracy:.4f}")
print(f"Precision : {precision:.4f}")
print(f"Recall    : {recall:.4f}")
print(f"F1 Score  : {f1:.4f}")
print(f"Train Time: {train_time:.2f} sec")

# =========================================
# CLASSIFICATION REPORT
# =========================================

report = classification_report(y_test, y_pred)

with open("reports/classification_report.txt", "w") as f:
    f.write(report)

print("\nClassification Report Saved")

# =========================================
# CONFUSION MATRIX
# =========================================

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.title("Random Forest Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.savefig("plots/confusion_matrix.png")
plt.close()

# =========================================
# FEATURE IMPORTANCE
# =========================================

importance = model.feature_importances_

feat_imp = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importance
}).sort_values(by="Importance", ascending=False)

feat_imp.to_csv("reports/feature_importance.csv", index=False)

# Top 20 plot
plt.figure(figsize=(8,6))
top20 = feat_imp.head(20)

sns.barplot(
    x="Importance",
    y="Feature",
    data=top20
)

plt.title("Top 20 Important Features")
plt.tight_layout()
plt.savefig("plots/feature_importance.png")
plt.close()

# =========================================
# SAVE MODEL
# =========================================

joblib.dump(model, "models/random_forest.pkl")

# =========================================
# FINAL OUTPUT
# =========================================

print("\n===================================")
print("RANDOM FOREST TRAINING COMPLETE")
print("===================================")

print("\nSaved Files:")
print("- models/random_forest.pkl")
print("- models/scaler.pkl")
print("- reports/classification_report.txt")
print("- reports/feature_importance.csv")
print("- plots/confusion_matrix.png")
print("- plots/feature_importance.png")

print("\nDyslexAid Phase 1 DONE 🚀")