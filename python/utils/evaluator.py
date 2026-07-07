import time

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)


def evaluate_model(

    model,
    model_name,
    X_train,
    X_test,
    y_train,
    y_test,

):

    # ----------------------------
    # Training
    # ----------------------------

    start = time.time()

    model.fit(

        X_train,

        y_train

    )

    training_time = time.time() - start

    # ----------------------------
    # Prediction
    # ----------------------------

    start = time.time()

    predictions = model.predict(

        X_test

    )

    prediction_time = time.time() - start

    # ----------------------------
    # Metrics
    # ----------------------------

    accuracy = accuracy_score(

        y_test,

        predictions

    )

    precision = precision_score(

        y_test,

        predictions,

        average="weighted",

        zero_division=0

    )

    recall = recall_score(

        y_test,

        predictions,

        average="weighted",

        zero_division=0

    )

    f1 = f1_score(

        y_test,

        predictions,

        average="weighted",

        zero_division=0

    )

    results = {

        "Model": model_name,

        "Accuracy": accuracy,

        "Precision": precision,

        "Recall": recall,

        "F1 Score": f1,

        "Training Time": training_time,

        "Prediction Time": prediction_time,

    }

    return model, predictions, results