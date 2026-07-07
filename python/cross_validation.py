import pandas as pd

from sklearn.model_selection import StratifiedKFold
from sklearn.model_selection import cross_val_score

from ml_models.random_forest_model import get_random_forest
from ml_models.xgboost_model import get_xgboost
from ml_models.lightgbm_model import get_lightgbm
from ml_models.svm_models import get_svm

from sklearn.preprocessing import StandardScaler

# ==========================================
# Load Dataset
# ==========================================

print("\nLoading Dataset...")

df = pd.read_csv("labels/labeled_dataset.csv")

drop_columns = [

    "User_ID",
    "Target_Text",
    "Speech_Text",
    "Handwriting_Text",
    "Timestamp",
    "Severity"

]

existing = [

    c for c in drop_columns

    if c in df.columns

]

df.drop(

    columns=existing,

    inplace=True

)
# ==========================================
# Remove Leakage Features
# ==========================================

leakage_columns = [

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

existing = [

    c for c in leakage_columns

    if c in df.columns

]

df.drop(

    columns=existing,

    inplace=True

)

X = df.drop(columns=["Label"])

y = df["Label"]

# ==========================================
# Scaling
# ==========================================

scaler = StandardScaler()

X = scaler.fit_transform(X)

# ==========================================
# 5 Fold
# ==========================================

kfold = StratifiedKFold(

    n_splits=5,

    shuffle=True,

    random_state=42

)

# ==========================================
# Models
# ==========================================

models = {

    "Random Forest": get_random_forest(),

    "XGBoost": get_xgboost(),

    "LightGBM": get_lightgbm(),

    "SVM": get_svm()

}

print("\n======================================")
print("5-FOLD CROSS VALIDATION")
print("======================================\n")

for name, model in models.items():

    scores = cross_val_score(

        model,

        X,

        y,

        cv=kfold,

        scoring="accuracy",

        n_jobs=-1

    )

    print("--------------------------------------")
    print(name)
    print("--------------------------------------")

    for i, score in enumerate(scores, start=1):

        print(f"Fold {i} : {score:.4f}")

    print()

    print(f"Mean Accuracy : {scores.mean():.4f}")

    print(f"Std Dev       : {scores.std():.4f}")

    print()