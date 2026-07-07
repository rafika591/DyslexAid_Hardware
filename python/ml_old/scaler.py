from sklearn.preprocessing import StandardScaler


class FeatureScaler:

    def __init__(self):

        self.scaler = StandardScaler()

    # ---------------------------------------
    # Fit and Transform Training Data
    # ---------------------------------------

    def fit_transform(

        self,

        X_train,

    ):

        X_train_scaled = self.scaler.fit_transform(

            X_train

        )

        print()

        print("========================================")
        print("FEATURE SCALING")
        print("========================================")

        print()

        print("Training Data Scaled Successfully")

        print()

        return X_train_scaled

    # ---------------------------------------
    # Transform Testing Data
    # ---------------------------------------

    def transform(

        self,

        X_test,

    ):

        X_test_scaled = self.scaler.transform(

            X_test

        )

        print("Testing Data Scaled Successfully")

        print()

        return X_test_scaled


if __name__ == "__main__":

    from dataset_loader import DatasetLoader
    from feature_selector import FeatureSelector
    from label_encoder import LabelEncoder
    from train_test_splitter import TrainTestSplitter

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

    print("Train Shape :", X_train.shape)

    print("Test Shape  :", X_test.shape)