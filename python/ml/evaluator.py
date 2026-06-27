from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report


class ModelEvaluator:

    # ---------------------------------------
    # Evaluate Model
    # ---------------------------------------

    def evaluate(

        self,

        y_true,

        y_pred,

    ):

        accuracy = accuracy_score(

            y_true,

            y_pred,

        )

        precision = precision_score(

            y_true,

            y_pred,

            average="weighted",

            zero_division=0,

        )

        recall = recall_score(

            y_true,

            y_pred,

            average="weighted",

            zero_division=0,

        )

        f1 = f1_score(

            y_true,

            y_pred,

            average="weighted",

            zero_division=0,

        )

        matrix = confusion_matrix(

            y_true,

            y_pred,

        )

        report = classification_report(

            y_true,

            y_pred,

            zero_division=0,

        )

        print()

        print("========================================")
        print("MODEL EVALUATION")
        print("========================================")

        print()

        print(f"Accuracy  : {accuracy:.4f}")
        print(f"Precision : {precision:.4f}")
        print(f"Recall    : {recall:.4f}")
        print(f"F1 Score  : {f1:.4f}")

        print()

        print("Confusion Matrix")

        print(matrix)

        print()

        print("Classification Report")

        print(report)

        print()

        return {

            "accuracy": accuracy,

            "precision": precision,

            "recall": recall,

            "f1": f1,

            "confusion_matrix": matrix,

            "classification_report": report,

        }
if __name__ == "__main__":
    
    from dataset_loader import DatasetLoader
    from feature_selector import FeatureSelector
    from label_encoder import LabelEncoder
    from train_test_splitter import TrainTestSplitter
    from scaler import FeatureScaler
    from random_forest import RandomForestModel

    loader = DatasetLoader()

    df = loader.load()

    selector = FeatureSelector()

    X, y = selector.select(df)

    encoder = LabelEncoder()

    y = encoder.encode(y)

    splitter = TrainTestSplitter()

    X_train, X_test, y_train, y_test = splitter.split(

        X,

        y,

    )

    scaler = FeatureScaler()

    X_train = scaler.fit_transform(

        X_train

    )

    X_test = scaler.transform(

        X_test

    )

    model = RandomForestModel()

    model.train(

        X_train,

        y_train,

    )

    predictions = model.predict(

        X_test

    )

    evaluator = ModelEvaluator()

    results = evaluator.evaluate(

        y_test,

        predictions,

    )