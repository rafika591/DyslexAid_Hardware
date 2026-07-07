from xgboost import XGBClassifier


def get_xgboost():

    model = XGBClassifier(

        n_estimators=300,

        learning_rate=0.05,

        max_depth=6,

        subsample=0.8,

        colsample_bytree=0.8,

        objective="multi:softprob",

        eval_metric="mlogloss",

        random_state=42,

        verbosity=0

    )

    return model