import pandas as pd
import joblib

from sklearn.model_selection import RandomizedSearchCV
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from ml_models.random_forest_model import get_random_forest
from ml_models.svm_models import get_svm
from ml_models.xgboost_model import get_xgboost
from ml_models.lightgbm_model import get_lightgbm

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

cv=StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

models = {

"Random Forest":(
Pipeline([
("scaler",StandardScaler()),
("model",get_random_forest())
]),
{
"model__n_estimators":[100,200,300,500],
"model__max_depth":[10,20,30,None],
"model__min_samples_split":[2,5,10],
"model__min_samples_leaf":[1,2,4]
}
),

"SVM":(
Pipeline([
("scaler",StandardScaler()),
("model",get_svm())
]),
{
"model__C":[0.1,1,5,10,20],
"model__gamma":["scale","auto",0.01,0.001],
"model__kernel":["rbf","linear"]
}
),

"XGBoost":(
Pipeline([
("scaler",StandardScaler()),
("model",get_xgboost())
]),
{
"model__n_estimators":[100,200,300],
"model__max_depth":[3,5,7,9],
"model__learning_rate":[0.01,0.05,0.1,0.2],
"model__subsample":[0.7,0.8,1.0],
"model__colsample_bytree":[0.7,0.8,1.0]
}
),

"LightGBM":(
Pipeline([
("scaler",StandardScaler()),
("model",get_lightgbm())
]),
{
"model__n_estimators":[100,200,300],
"model__learning_rate":[0.01,0.05,0.1],
"model__num_leaves":[31,50,70],
"model__max_depth":[-1,10,20,30]
}
)

}

best_score=0
best_model=None
best_name=""

for name,(pipe,param) in models.items():

    print(f"\n{name}")

    search=RandomizedSearchCV(

        estimator=pipe,

        param_distributions=param,

        n_iter=20,

        cv=cv,

        scoring="accuracy",

        random_state=42,

        n_jobs=-1

    )

    search.fit(X,y)

    print("Best Accuracy :",round(search.best_score_,4))
    print("Best Params :",search.best_params_)

    if search.best_score_>best_score:

        best_score=search.best_score_
        best_model=search.best_estimator_
        best_name=name

print("\n==============================")
print("BEST MODEL")
print("==============================")
print(best_name)
print(best_score)

joblib.dump(
    best_model,
    "models/best_model_tuned.pkl"
)

print("\nSaved Successfully")