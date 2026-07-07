import os
import csv
from datetime import datetime


class CSVLogger:

    def __init__(self):

        # ==========================================
        # ROOT FOLDERS
        # ==========================================

        self.root_folder = "logs"

        self.dataset_folder = os.path.join(

            self.root_folder,

            "dataset"

        )

        self.prediction_folder = os.path.join(

            self.root_folder,

            "prediction"

        )

        self.testing_folder = os.path.join(

            self.root_folder,

            "testing"

        )

        self.create_folders()

        # ==========================================
        # SESSION
        # ==========================================

        self.session_time = datetime.now().strftime(

            "%Y%m%d_%H%M%S"

        )

        self.dataset_file = os.path.join(

            self.dataset_folder,

            f"dataset_{self.session_time}.csv"

        )

        self.prediction_file = os.path.join(

            self.prediction_folder,

            f"prediction_{self.session_time}.csv"

        )

        self.testing_file = os.path.join(

            self.testing_folder,

            f"testing_{self.session_time}.csv"

        )

    # =====================================================
    # CREATE DIRECTORIES
    # =====================================================

    def create_folders(self):

        os.makedirs(

            self.dataset_folder,

            exist_ok=True

        )

        os.makedirs(

            self.prediction_folder,

            exist_ok=True

        )

        os.makedirs(

            self.testing_folder,

            exist_ok=True

        )

    # =====================================================
    # CREATE CSV
    # =====================================================

    def create_csv(

        self,

        file_path,

        headers

    ):

        if not os.path.exists(file_path):

            with open(

                file_path,

                "w",

                newline="",

                encoding="utf-8"

            ) as file:

                writer = csv.writer(file)

                writer.writerow(headers)

    # =====================================================
    # WRITE ROW
    # =====================================================

    def append_row(

        self,

        file_path,

        row

    ):

        with open(

            file_path,

            "a",

            newline="",

            encoding="utf-8"

        ) as file:

            writer = csv.writer(file)

            writer.writerow(row)
                # =====================================================
    # DATASET LOGGER
    # =====================================================

    def log_dataset(

        self,

        feature_dict

    ):

        headers = list(

            feature_dict.keys()

        )

        values = list(

            feature_dict.values()

        )

        self.create_csv(

            self.dataset_file,

            headers

        )

        self.append_row(

            self.dataset_file,

            values

        )

    # =====================================================
    # PREDICTION LOGGER
    # =====================================================

    def log_prediction(

        self,

        feature_dict,

        prediction,

        confidence

    ):

        data = feature_dict.copy()

        data["Prediction"] = prediction

        data["Confidence"] = confidence

        headers = list(

            data.keys()

        )

        values = list(

            data.values()

        )

        self.create_csv(

            self.prediction_file,

            headers

        )

        self.append_row(

            self.prediction_file,

            values

        )

    # =====================================================
    # TEST LOGGER
    # =====================================================

    def log_testing(

        self,

        feature_dict,

        remarks=""

    ):

        data = feature_dict.copy()

        data["Remarks"] = remarks

        headers = list(

            data.keys()

        )

        values = list(

            data.values()

        )

        self.create_csv(

            self.testing_file,

            headers

        )

        self.append_row(

            self.testing_file,

            values

        )

    # =====================================================
    # CURRENT FILES
    # =====================================================

    def get_current_files(self):

        return {

            "dataset": self.dataset_file,

            "prediction": self.prediction_file,

            "testing": self.testing_file

        }
            # =====================================================
    # SESSION SUMMARY
    # =====================================================

    def session_summary(self):

        return {

            "session_time": self.session_time,

            "dataset_file": self.dataset_file,

            "prediction_file": self.prediction_file,

            "testing_file": self.testing_file

        }

    # =====================================================
    # SAVE SESSION REPORT
    # =====================================================

    def save_session_report(

        self,

        report_dict

    ):

        report_file = os.path.join(

            self.root_folder,

            f"session_{self.session_time}.csv"

        )

        headers = list(

            report_dict.keys()

        )

        values = list(

            report_dict.values()

        )

        self.create_csv(

            report_file,

            headers

        )

        self.append_row(

            report_file,

            values

        )

    # =====================================================
    # RESET SESSION
    # =====================================================

    def reset_session(self):

        self.session_time = datetime.now().strftime(

            "%Y%m%d_%H%M%S"

        )

        self.dataset_file = os.path.join(

            self.dataset_folder,

            f"dataset_{self.session_time}.csv"

        )

        self.prediction_file = os.path.join(

            self.prediction_folder,

            f"prediction_{self.session_time}.csv"

        )

        self.testing_file = os.path.join(

            self.testing_folder,

            f"testing_{self.session_time}.csv"

        )

    # =====================================================
    # FILE EXISTS
    # =====================================================

    def file_exists(

        self,

        file_path

    ):

        return os.path.exists(

            file_path

        )

    # =====================================================
    # GET LOGGER STATUS
    # =====================================================

    def status(self):

        return {

            "dataset_ready":

                self.file_exists(

                    self.dataset_file

                ),

            "prediction_ready":

                self.file_exists(

                    self.prediction_file

                ),

            "testing_ready":

                self.file_exists(

                    self.testing_file

                )

        }