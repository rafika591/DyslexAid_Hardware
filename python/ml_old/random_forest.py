from sklearn.ensemble import RandomForestClassifier


class RandomForestModel:

    def __init__(

        self,

        n_estimators=100,

        random_state=42,

    ):

        self.model = RandomForestClassifier(

            n_estimators=n_estimators,

            random_state=random_state,

        )

    # ---------------------------------------
    # Train Model
    # ---------------------------------------

    def train(

        self,

        X_train,

        y_train,

    ):

        self.model.fit(

            X_train,

            y_train,

        )

        print()

        print("========================================")
        print("RANDOM FOREST TRAINING")
        print("========================================")

        print()

        print("Model Trained Successfully")

        print()

    # ---------------------------------------
    # Predict
    # ---------------------------------------

    def predict(

        self,

        X_test,

    ):

        predictions = self.model.predict(

            X_test

        )

        return predictions

    # ---------------------------------------
    # Prediction Probability
    # ---------------------------------------

    def predict_probability(

        self,

        X_test,

    ):

        return self.model.predict_proba(

            X_test

        )


if __name__ == "__main__":

    from dataset_loader import DatasetLoader

    from feature_selector import FeatureSelector

    from label_encoder import LabelEncoder

    from train_test_splitter import TrainTestSplitter

    from scaler import FeatureScaler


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


    rf = RandomForestModel()

    rf.train(

        X_train,

        y_train,

    )


    predictions = rf.predict(

        X_test

    )


    print("Predictions")

    print(predictions)

    print()