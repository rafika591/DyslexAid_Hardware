import pandas as pd


class LabelRules:

    def assign_labels(self, df):

        # ------------------------------------
        # Percentile Thresholds
        # ------------------------------------

        q25 = df["Risk_Score"].quantile(0.25)

        q50 = df["Risk_Score"].quantile(0.50)

        q75 = df["Risk_Score"].quantile(0.75)

        labels = []

        severity = []

        for score in df["Risk_Score"]:

            if score <= q25:

                labels.append(0)

                severity.append("Normal")

            elif score <= q50:

                labels.append(1)

                severity.append("Mild")

            elif score <= q75:

                labels.append(2)

                severity.append("Moderate")

            else:

                labels.append(3)

                severity.append("Severe")

        df["Label"] = labels

        df["Severity"] = severity

        return df