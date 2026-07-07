import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

print("\nLoading Dataset...")

df = pd.read_csv("labels/labeled_dataset.csv")

drop_columns=[
    "User_ID","Target_Text","Speech_Text",
    "Handwriting_Text","Timestamp","Severity"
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

feature_names=X.columns

X_train,X_test,y_train,y_test=train_test_split(
    X,
    y,
    test_size=0.20,
    stratify=y,
    random_state=42
)

print("Loading Model...")

model=joblib.load("models/best_model.pkl")

# Pipeline support

if hasattr(model,"named_steps"):
    estimator=model.named_steps["model"]
else:
    estimator=model

print("\nCalculating Feature Importance...")

# -----------------------------
# Tree Models
# -----------------------------

if hasattr(estimator,"feature_importances_"):

    importance=estimator.feature_importances_

# -----------------------------
# SVM
# -----------------------------

else:

    result=permutation_importance(

        model,

        X_test,

        y_test,

        scoring="accuracy",

        n_repeats=10,

        random_state=42,

        n_jobs=-1

    )

    importance=result.importances_mean

importance_df=pd.DataFrame({

    "Feature":feature_names,

    "Importance":importance

})

importance_df.sort_values(

    by="Importance",

    ascending=False,

    inplace=True

)

importance_df.to_csv(

    "reports/feature_importance.csv",

    index=False

)

print("\n==============================")
print("TOP 20 FEATURES")
print("==============================\n")

print(importance_df.head(20))

plt.figure(figsize=(12,8))

plt.barh(

    importance_df["Feature"][:20],

    importance_df["Importance"][:20]

)

plt.gca().invert_yaxis()

plt.xlabel("Importance")

plt.title("Top 20 Important Features")

plt.tight_layout()

plt.savefig(

    "plots/feature_importance.png",

    dpi=300

)

plt.close()

print("\nFeature Importance Saved Successfully")