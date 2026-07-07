from sklearn.model_selection import train_test_split


class TrainTestSplitter:

    def __init__(

        self,

        test_size=0.20,

        random_state=42,

    ):

        self.test_size = test_size

        self.random_state = random_state

    # ---------------------------------------
    # Train Test Split
    # ---------------------------------------

    def split(

        self,

        X,

        y,

    ):

        X_train, X_test, y_train, y_test = train_test_split(

            X,

            y,

            test_size=self.test_size,

            random_state=self.random_state,

            stratify=y,

        )

        print()

        print("========================================")
        print("TRAIN TEST SPLIT")
        print("========================================")

        print()

        print("Training Samples :", len(X_train))

        print("Testing Samples  :", len(X_test))

        print()

        print("X Train Shape :", X_train.shape)

        print("X Test Shape  :", X_test.shape)

        print()

        print("y Train Shape :", y_train.shape)

        print("y Test Shape  :", y_test.shape)

        print()

        return (

            X_train,

            X_test,

            y_train,

            y_test,

        )


if __name__ == "__main__":

    from dataset_loader import DatasetLoader

    from feature_selector import FeatureSelector

    from label_encoder import LabelEncoder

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