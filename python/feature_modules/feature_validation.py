import numpy as np


def validate_features(df):

    print()
    print("========================================")
    print("FEATURE VALIDATION REPORT")
    print("========================================")
    print()

    # ---------------------------------------
    # Dataset Shape
    # ---------------------------------------

    print("Rows :", len(df))
    print("Columns :", len(df.columns))

    print()

    # ---------------------------------------
    # Missing Values
    # ---------------------------------------

    missing = df.isnull().sum()

    print("Missing Values")

    print(missing)

    print()

    # ---------------------------------------
    # Infinite Values
    # ---------------------------------------

    infinite = np.isinf(

        df.select_dtypes(include=np.number)

    ).sum()
    # ---------------------------------------
    # Duplicate Rows
    # ---------------------------------------

    duplicates = df.duplicated().sum()

    print("Duplicate Rows :", duplicates)

    print()
        # ---------------------------------------
    # Constant Features
    # ---------------------------------------

    constant_columns = []

    for column in df.columns:

        if df[column].nunique() <= 1:

            constant_columns.append(column)

    print("Constant Features")

    if len(constant_columns) == 0:

        print("None")

    else:

        for column in constant_columns:

            print(column)

    print()
        # ---------------------------------------
    # Zero Variance Features
    # ---------------------------------------

    numeric = df.select_dtypes(include=np.number)

    variance = numeric.var()

    zero_variance = variance[
        variance == 0
    ]

    print("Zero Variance Features")

    if len(zero_variance) == 0:

        print("None")

    else:

        print(zero_variance)

    print()
        # ---------------------------------------
    # Dataset Memory Usage
    # ---------------------------------------

    memory = (

        df.memory_usage(

            deep=True

        ).sum()

        / 1024

    )

    print(

        f"Memory Usage : {memory:.2f} KB"

    )

    print()
        # ---------------------------------------
    # Dataset Health Score
    # ---------------------------------------

    health = 100

    health -= missing.sum()

    health -= infinite.sum()

    health -= duplicates

    health -= len(constant_columns)

    if health < 0:

        health = 0

    print(

        f"Dataset Health Score : {health}/100"

    )

    print()
    print("Infinite Values")

    print(infinite)

    print("========================================")
    print("VALIDATION COMPLETED")
    print("========================================")
    print()