import pandas as pd


def safe_divide(numerator, denominator):

    if denominator == 0:
        return 0.0

    return numerator / denominator


def count_words(sentence):

    if pd.isna(sentence):
        return 0

    return len(
        str(sentence).split()
    )


def ms_to_seconds(milliseconds):

    return milliseconds / 1000.0


def normalize_percentage(value):

    return value / 100.0