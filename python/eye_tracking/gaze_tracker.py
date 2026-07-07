import math
from collections import deque


class GazeTracker:

    def __init__(self):

        # ==========================================
        # GAZE
        # ==========================================

        self.horizontal = "CENTER"

        self.vertical = "CENTER"

        self.horizontal_ratio = 0.50

        self.vertical_ratio = 0.50

        # ==========================================
        # HISTORY
        # ==========================================

        self.history_size = 5

        self.horizontal_history = deque(

            maxlen=self.history_size

        )

        self.vertical_history = deque(

            maxlen=self.history_size

        )

        # ==========================================
        # THRESHOLDS
        # ==========================================

        self.LEFT_THRESHOLD = 0.35

        self.RIGHT_THRESHOLD = 0.65

        self.UP_THRESHOLD = 0.35

        self.DOWN_THRESHOLD = 0.65

    # =====================================================
    # EUCLIDEAN DISTANCE
    # =====================================================

    def distance(

        self,

        p1,

        p2

    ):

        return math.sqrt(

            (p1[0]-p2[0])**2 +

            (p1[1]-p2[1])**2

        )

    # =====================================================
    # IRIS CENTER
    # =====================================================

    def iris_center(

        self,

        iris_points

    ):

        x = 0

        y = 0

        total = len(

            iris_points

        )

        for point in iris_points:

            x += point[0]

            y += point[1]

        return (

            int(x / total),

            int(y / total)

        )

    # =====================================================
    # HORIZONTAL RATIO
    # =====================================================

    def calculate_horizontal_ratio(

        self,

        left_corner,

        iris,

        right_corner

    ):

        left_distance = self.distance(

            left_corner,

            iris

        )

        eye_width = self.distance(

            left_corner,

            right_corner

        )

        if eye_width == 0:

            return 0.50

        ratio = (

            left_distance /

            eye_width

        )

        return ratio

    # =====================================================
    # VERTICAL RATIO
    # =====================================================

    def calculate_vertical_ratio(

        self,

        upper,

        iris,

        lower

    ):

        top_distance = self.distance(

            upper,

            iris

        )

        eye_height = self.distance(

            upper,

            lower

        )

        if eye_height == 0:

            return 0.50

        ratio = (

            top_distance /

            eye_height

        )

        return ratio
        # =====================================================
    # SMOOTH VALUES
    # =====================================================

    def smooth_value(

        self,

        history,

        value

    ):

        history.append(value)

        return sum(history) / len(history)

    # =====================================================
    # HORIZONTAL CLASSIFICATION
    # =====================================================

    def classify_horizontal(

        self,

        ratio

    ):

        if ratio < self.LEFT_THRESHOLD:

            return "LEFT"

        elif ratio > self.RIGHT_THRESHOLD:

            return "RIGHT"

        else:

            return "CENTER"

    # =====================================================
    # VERTICAL CLASSIFICATION
    # =====================================================

    def classify_vertical(

        self,

        ratio

    ):

        if ratio < self.UP_THRESHOLD:

            return "UP"

        elif ratio > self.DOWN_THRESHOLD:

            return "DOWN"

        else:

            return "CENTER"

    # =====================================================
    # MAIN GAZE UPDATE
    # =====================================================

    def update(

        self,

        left_corner,

        right_corner,

        upper_lid,

        lower_lid,

        iris_points

    ):

        # -----------------------------------------
        # Iris Center
        # -----------------------------------------

        iris = self.iris_center(

            iris_points

        )

        # -----------------------------------------
        # Raw Ratios
        # -----------------------------------------

        horizontal = self.calculate_horizontal_ratio(

            left_corner,

            iris,

            right_corner

        )

        vertical = self.calculate_vertical_ratio(

            upper_lid,

            iris,

            lower_lid

        )

        # -----------------------------------------
        # Smoothing
        # -----------------------------------------

        self.horizontal_ratio = self.smooth_value(

            self.horizontal_history,

            horizontal

        )

        self.vertical_ratio = self.smooth_value(

            self.vertical_history,

            vertical

        )

        # -----------------------------------------
        # Classification
        # -----------------------------------------

        self.horizontal = self.classify_horizontal(

            self.horizontal_ratio

        )

        self.vertical = self.classify_vertical(

            self.vertical_ratio

        )

        return {

            "horizontal": self.horizontal,

            "vertical": self.vertical,

            "horizontal_ratio": round(

                self.horizontal_ratio,

                4

            ),

            "vertical_ratio": round(

                self.vertical_ratio,

                4

            ),

            "iris_center": iris

        }
    # =====================================================
    # CALIBRATION
    # =====================================================

    def calibrate(

        self,

        horizontal,

        vertical

    ):

        self.horizontal_ratio = horizontal

        self.vertical_ratio = vertical

    # =====================================================
    # GAZE CONFIDENCE
    # =====================================================

    def confidence(self):

        score = 100

        if abs(self.horizontal_ratio - 0.50) > 0.40:

            score -= 10

        if abs(self.vertical_ratio - 0.50) > 0.40:

            score -= 10

        if score < 0:

            score = 0

        return score

    # =====================================================
    # SACCADE DETECTION
    # =====================================================

    def detect_saccade(

        self,

        previous_iris,

        current_iris

    ):

        movement = self.distance(

            previous_iris,

            current_iris

        )

        if movement > 18:

            return True

        return False

    # =====================================================
    # FIXATION DETECTION
    # =====================================================

    def detect_fixation(

        self,

        previous_iris,

        current_iris

    ):

        movement = self.distance(

            previous_iris,

            current_iris

        )

        if movement < 3:

            return True

        return False

    # =====================================================
    # FINAL RESULT
    # =====================================================

    def get_results(self):

        return {

            "direction": self.horizontal,

            "vertical": self.vertical,

            "horizontal_ratio": round(

                self.horizontal_ratio,

                4

            ),

            "vertical_ratio": round(

                self.vertical_ratio,

                4

            ),

            "confidence": self.confidence()

        }