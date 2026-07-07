import os
import joblib
import warnings
import pandas as pd

from utils.data_loader import load_dataset
from utils.evaluator import evaluate_model

from ml_models.random_forest_model import get_random_forest
from ml_models.xgboost_model import get_xgboost
from ml_models.lightgbm_model import get_lightgbm
from ml_models.svm_models import get_svm

warnings.filterwarnings("ignore")

# ==========================================
# Create Output Folders
# ==========================================

os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("plots", exist_ok=True)

# ==========================================
# Load Dataset
# ==========================================

print()
print("=========================================")
print("Loading Dataset")
print("=========================================")

(
    X_train,
    X_test,
    y_train,
    y_test,
    scaler,
    feature_names

) = load_dataset()

joblib.dump(
    scaler,
    "models/scaler.pkl"
)

print("Dataset Loaded Successfully")
print()

# ==========================================
# Load Models
# ==========================================

models = [

    ("Random Forest", get_random_forest()),

    ("XGBoost", get_xgboost()),

    ("LightGBM", get_lightgbm()),

    ("SVM", get_svm())

]

results = []

best_model = None
best_predictions = None
best_model_name = ""
best_accuracy = 0.0

print("=========================================")
print("Training Models")
print("=========================================")
print()

# ==========================================
# Train Every Model
# ==========================================

for model_name, model in models:

    print("-----------------------------------------")
    print(model_name)
    print("-----------------------------------------")

    trained_model, predictions, metrics = evaluate_model(

        model=model,

        model_name=model_name,

        X_train=X_train,

        X_test=X_test,

        y_train=y_train,

        y_test=y_test

    )

    results.append(metrics)

    print(f"Accuracy        : {metrics['Accuracy']:.4f}")
    print(f"Precision       : {metrics['Precision']:.4f}")
    print(f"Recall          : {metrics['Recall']:.4f}")
    print(f"F1 Score        : {metrics['F1 Score']:.4f}")
    print(f"Training Time   : {metrics['Training Time']:.3f} sec")
    print(f"Prediction Time : {metrics['Prediction Time']:.3f} sec")
    print()

    if metrics["Accuracy"] > best_accuracy:

        best_accuracy = metrics["Accuracy"]

        best_model = trained_model

        best_predictions = predictions

        best_model_name = model_name

print()
print("=========================================")
print("Training Finished")
print("=========================================")
print()
from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay,
)

import matplotlib.pyplot as plt

# ==========================================
# Model Comparison
# ==========================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(

    by="Accuracy",

    ascending=False

)

results_df.to_csv(

    "reports/model_comparison.csv",

    index=False

)

print("Model Comparison Saved")
print()

print(results_df)

# ==========================================
# Save Best Model
# ==========================================

joblib.dump(

    best_model,

    "models/best_model.pkl"

)

print()

print("Best Model Saved Successfully")

print("Best Model :", best_model_name)

print("Accuracy   :", round(best_accuracy,4))

print()

# ==========================================
# Feature Importance
# ==========================================

if hasattr(best_model, "feature_importances_"):

    importance_df = pd.DataFrame({

        "Feature": feature_names,

        "Importance": best_model.feature_importances_

    })

    importance_df = importance_df.sort_values(

        by="Importance",

        ascending=False

    )

    importance_df.to_csv(

        "reports/feature_importance.csv",

        index=False

    )

    plt.figure(figsize=(10,8))

    top20 = importance_df.head(20)

    plt.barh(

        top20["Feature"],

        top20["Importance"]

    )

    plt.gca().invert_yaxis()

    plt.title(

        f"{best_model_name} Feature Importance"

    )

    plt.tight_layout()

    plt.savefig(

        "plots/feature_importance.png",

        dpi=300

    )

    plt.close()

    print("Feature Importance Saved")

    print()

# ==========================================
# Confusion Matrix
# ==========================================

cm = confusion_matrix(

    y_test,

    best_predictions

)

disp = ConfusionMatrixDisplay(

    confusion_matrix=cm

)

fig, ax = plt.subplots(

    figsize=(6,6)

)

disp.plot(

    ax=ax,

    cmap="Blues",

    colorbar=False

)

plt.title(

    f"{best_model_name} Confusion Matrix"

)

plt.tight_layout()

plt.savefig(

    "plots/confusion_matrix.png",

    dpi=300

)

plt.close()

print("Confusion Matrix Saved")

print()

# ==========================================
# Save Scaler Again (Safety)
# ==========================================

joblib.dump(

    scaler,

    "models/scaler.pkl"

)

# ==========================================
# Final Summary
# ==========================================

print()

print("=========================================")
print("DYSLEXAID ML TRAINING COMPLETED")
print("=========================================")

print()

print("Winner Model :")

print(best_model_name)

print()

print("Accuracy :")

print(round(best_accuracy,4))

print()

print("Saved Files")

print("-----------------------------------------")

print("models/best_model.pkl")

print("models/scaler.pkl")

print("reports/model_comparison.csv")

print("reports/feature_importance.csv")

print("plots/feature_importance.png")

print("plots/confusion_matrix.png")

print()

print("=========================================")
print("PHASE 2 COMPLETED SUCCESSFULLY")
print("=========================================")