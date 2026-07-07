import time


class FeatureExtractor:

    def __init__(self):

        # ==========================================
        # SESSION
        # ==========================================

        self.session_id = int(time.time())

        self.frame_number = 0

        self.timestamp = 0

        # ==========================================
        # FEATURE DICTIONARY
        # ==========================================

        self.features = {}

    # ======================================================
    # SESSION UPDATE
    # ======================================================

    def update_session(self):

        self.frame_number += 1

        self.timestamp = time.time()

    # ======================================================
    # BASIC FEATURES
    # ======================================================

    def add_basic_features(

        self,

        leftEAR,

        rightEAR,

        avgEAR

    ):

        self.features["session_id"] = self.session_id

        self.features["frame"] = self.frame_number

        self.features["timestamp"] = round(

            self.timestamp,

            3

        )

        self.features["leftEAR"] = round(

            leftEAR,

            4

        )

        self.features["rightEAR"] = round(

            rightEAR,

            4

        )

        self.features["avgEAR"] = round(

            avgEAR,

            4

        )

    # ======================================================
    # BLINK FEATURES
    # ======================================================

    def add_blink_features(

        self,

        blink_data

    ):

        self.features["blinkCount"] = blink_data["blink_count"]

        self.features["blinkRate"] = round(

            blink_data["blink_rate"],

            2

        )

        self.features["leftEyeOpen"] = int(

            blink_data["left_open"]

        )

        self.features["rightEyeOpen"] = int(

            blink_data["right_open"]

        )

    # ======================================================
    # GAZE FEATURES
    # ======================================================

    def add_gaze_features(

        self,

        gaze_data

    ):

        self.features["horizontalRatio"] = gaze_data["horizontal_ratio"]

        self.features["verticalRatio"] = gaze_data["vertical_ratio"]

        self.features["horizontalDirection"] = gaze_data["direction"]

        self.features["verticalDirection"] = gaze_data["vertical"]

        self.features["confidence"] = gaze_data["confidence"]
    # ======================================================
    # READING FEATURES
    # ======================================================

    def add_reading_features(

        self,

        reading_data

    ):

        self.features["readingTime"] = reading_data["reading_time"]

        self.features["readingSpeed"] = reading_data["reading_speed"]

        self.features["attentionScore"] = reading_data["attention_score"]

        self.features["fixationCount"] = reading_data["fixation_count"]

        self.features["averageFixation"] = reading_data["average_fixation"]

        self.features["totalFixationTime"] = reading_data["total_fixation_time"]

        self.features["currentFixationTime"] = reading_data["current_fixation_time"]

        self.features["saccadeCount"] = reading_data["saccade_count"]

        self.features["regressionCount"] = reading_data["regression_count"]

        self.features["directionChanges"] = reading_data["direction_changes"]

        self.features["leftMovement"] = reading_data["left_count"]

        self.features["rightMovement"] = reading_data["right_count"]

        self.features["centerMovement"] = reading_data["center_count"]

        self.features["upMovement"] = reading_data["up_count"]

        self.features["downMovement"] = reading_data["down_count"]

    # ======================================================
    # FEATURE VALIDATION
    # ======================================================

    def validate_features(self):

        for key, value in self.features.items():

            if value is None:

                self.features[key] = 0

    # ======================================================
    # FEATURE NORMALIZATION
    # ======================================================

    def normalize_strings(self):

        direction_map = {

            "LEFT": 0,

            "CENTER": 1,

            "RIGHT": 2,

            "UP": 0,

            "DOWN": 2

        }

        if "horizontalDirection" in self.features:

            self.features["horizontalDirection"] = direction_map.get(

                self.features["horizontalDirection"],

                1

            )

        if "verticalDirection" in self.features:

            self.features["verticalDirection"] = direction_map.get(

                self.features["verticalDirection"],

                1

            )
    # ======================================================
    # BUILD FEATURE VECTOR
    # ======================================================

    def build_feature_vector(

        self,

        leftEAR,

        rightEAR,

        avgEAR,

        blink_data,

        gaze_data,

        reading_data

    ):

        self.update_session()

        self.features = {}

        self.add_basic_features(

            leftEAR,

            rightEAR,

            avgEAR

        )

        self.add_blink_features(

            blink_data

        )

        self.add_gaze_features(

            gaze_data

        )

        self.add_reading_features(

            reading_data

        )

        self.validate_features()

        self.normalize_strings()

        return self.features

    # ======================================================
    # DATAFRAME
    # ======================================================

    def get_dataframe(self):

        import pandas as pd

        return pd.DataFrame(

            [self.features]

        )

    # ======================================================
    # FEATURE LIST
    # ======================================================

    def get_feature_vector(self):

        return list(

            self.features.values()

        )

    # ======================================================
    # FEATURE NAMES
    # ======================================================

    def get_feature_names(self):

        return list(

            self.features.keys()

        )

    # ======================================================
    # RESET
    # ======================================================

    def reset(self):

        self.features = {}

        self.frame_number = 0

        self.timestamp = 0