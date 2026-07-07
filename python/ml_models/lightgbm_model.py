from lightgbm import LGBMClassifier


def get_lightgbm():

    model = LGBMClassifier(

        n_estimators=300,

        learning_rate=0.05,

        random_state=42,

        verbose=-1

    )

    return model