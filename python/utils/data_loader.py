import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def load_dataset():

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

    feature_names = X.columns.tolist()

    X_train, X_test, y_train, y_test = train_test_split(

        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y

    )

    scaler = StandardScaler()

    X_train = scaler.fit_transform(X_train)

    X_test = scaler.transform(X_test)

    return (

        X_train,
        X_test,
        y_train,
        y_test,
        scaler,
        feature_names

    )