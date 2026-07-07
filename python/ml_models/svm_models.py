from sklearn.svm import SVC


def get_svm():

    model = SVC(

        kernel="rbf",

        C=10,

        gamma="scale",

        probability=True,

        random_state=42

    )

    return model