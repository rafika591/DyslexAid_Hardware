import pandas as pd


class SentenceManager:

    def __init__(self, csv_file="dataset/sentence_database/sentences.csv"):

        self.df = pd.read_csv(csv_file)

        self.current_index = 0

    # ----------------------------------------
    # Total Sentences
    # ----------------------------------------

    def total_sentences(self):

        return len(self.df)

    # ----------------------------------------
    # Current Sentence
    # ----------------------------------------

    def get_current_sentence(self):

        if self.current_index >= len(self.df):
            return None

        row = self.df.iloc[self.current_index]

        return row

    # ----------------------------------------
    # Current Text Only
    # ----------------------------------------

    def get_current_text(self):

        row = self.get_current_sentence()

        if row is None:
            return None

        return row["Sentence"]

    # ----------------------------------------
    # Current ID
    # ----------------------------------------

    def get_current_id(self):

        row = self.get_current_sentence()

        if row is None:
            return None

        return row["ID"]

    # ----------------------------------------
    # Move Next
    # ----------------------------------------

    def next_sentence(self):

        if self.current_index < len(self.df):

            self.current_index += 1
    # ----------------------------------------
# Get Sentence By Number
# ----------------------------------------

    def get_sentence(self, number):

        if number < 1:
            return None

        if number > len(self.df):
            return None

        return self.df.iloc[number - 1]
# ----------------------------------------
# Get Text By Number
# ----------------------------------------

    def get_text(self, number):

        row = self.get_sentence(number)

        if row is None:
            return None

        return row["Sentence"]


    # ----------------------------------------
    # Finished?
    # ----------------------------------------

    def is_finished(self):

        return self.current_index >= len(self.df)

    # ----------------------------------------
    # Reset
    # ----------------------------------------

    def reset(self):

        self.current_index = 0