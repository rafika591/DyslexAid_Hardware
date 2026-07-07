import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay,
    roc_auc_score
)

from sklearn.model_selection import train_test_split

print("\nLoading Dataset...")

df = pd.read_csv("labels/labeled_dataset.csv")

drop_columns=[
    "User_ID",
    "Target_Text",
    "Speech_Text",
    "Handwriting_Text",
    "Timestamp",
    "Severity"
]

existing=[c for c in drop_columns if c in df.columns]
df.drop(columns=existing,inplace=True)

leakage_columns=[
    "Risk_Score",
    "Overall_Cognitive_Score",
    "Learning_Efficiency_Score",
    "Dyslexia_Severity_Index",
    "Composite_Performance_Score",
    "Executive_Function_Index",
    "Language_Difficulty_Index",
    "Motor_Difficulty_Index",
    "Reading_Difficulty_Index",
    "Writing_Difficulty_Index"
]

existing=[c for c in leakage_columns if c in df.columns]
df.drop(columns=existing,inplace=True)

X=df.drop(columns=["Label"])
y=df["Label"]

X_train,X_test,y_train,y_test=train_test_split(
    X,
    y,
    test_size=0.20,
    stratify=y,
    random_state=42
)

print("Loading Model...")

model=joblib.load("models/best_model_tuned.pkl")

y_pred=model.predict(X_test)

print("\n==============================")
print("MODEL EVALUATION")
print("==============================")

print("Accuracy :",round(accuracy_score(y_test,y_pred),4))
print("Precision:",round(precision_score(y_test,y_pred,average="weighted"),4))
print("Recall   :",round(recall_score(y_test,y_pred,average="weighted"),4))
print("F1 Score :",round(f1_score(y_test,y_pred,average="weighted"),4))

print("\nClassification Report\n")
print(classification_report(y_test,y_pred))

cm=confusion_matrix(y_test,y_pred)

disp=ConfusionMatrixDisplay(cm)

disp.plot(cmap="Blues")

plt.tight_layout()

plt.savefig("plots/confusion_matrix_tuned.png")

plt.close()

print("\nConfusion Matrix Saved")