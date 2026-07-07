import time


class ReadingTracker:

    def __init__(self):

        # ==========================================
        # SESSION
        # ==========================================

        self.start_time = time.time()

        self.last_update = time.time()

        # ==========================================
        # COUNTERS
        # ==========================================

        self.fixation_count = 0

        self.regression_count = 0

        self.direction_changes = 0

        self.left_count = 0

        self.right_count = 0

        self.center_count = 0

        self.up_count = 0

        self.down_count = 0

        # ==========================================
        # STATE
        # ==========================================

        self.previous_direction = "CENTER"

        self.previous_vertical = "CENTER"

        self.previous_iris = None

        self.fixation_start = None

        self.current_fixation_time = 0

        self.total_fixation_time = 0

        self.saccade_count = 0

        # ==========================================
        # READING
        # ==========================================

        self.reading_time = 0

        self.reading_speed = 0

        self.attention_score = 100

    # =====================================================
    # UPDATE TIMER
    # =====================================================

    def update_time(self):

        self.reading_time = (

            time.time()

            -

            self.start_time

        )

    # =====================================================
    # DIRECTION COUNTER
    # =====================================================

    def count_direction(

        self,

        direction,

        vertical

    ):

        if direction == "LEFT":

            self.left_count += 1

        elif direction == "RIGHT":

            self.right_count += 1

        else:

            self.center_count += 1

        if vertical == "UP":

            self.up_count += 1

        elif vertical == "DOWN":

            self.down_count += 1

    # =====================================================
    # DIRECTION CHANGE
    # =====================================================

    def detect_direction_change(

        self,

        direction

    ):

        if direction != self.previous_direction:

            self.direction_changes += 1

            self.previous_direction = direction
            # =====================================================
    # FIXATION DETECTION
    # =====================================================

    def update_fixation(

        self,

        is_fixation

    ):

        current_time = time.time()

        if is_fixation:

            if self.fixation_start is None:

                self.fixation_start = current_time

            self.current_fixation_time = (

                current_time -

                self.fixation_start

            )

        else:

            if self.fixation_start is not None:

                self.total_fixation_time += (

                    current_time -

                    self.fixation_start

                )

                self.fixation_count += 1

                self.fixation_start = None

                self.current_fixation_time = 0

    # =====================================================
    # SACCADE DETECTION
    # =====================================================

    def update_saccade(

        self,

        is_saccade

    ):

        if is_saccade:

            self.saccade_count += 1

    # =====================================================
    # REGRESSION DETECTION
    # =====================================================

    def detect_regression(

        self,

        direction

    ):

        if (

            self.previous_direction == "RIGHT"

            and

            direction == "LEFT"

        ):

            self.regression_count += 1

        self.previous_direction = direction

    # =====================================================
    # READING SPEED
    # =====================================================

    def calculate_reading_speed(self):

        if self.reading_time <= 0:

            return 0

        self.reading_speed = (

            self.direction_changes /

            self.reading_time

        )

        return self.reading_speed

    # =====================================================
    # ATTENTION SCORE
    # =====================================================

    def calculate_attention(self):

        score = 100

        score -= self.regression_count * 2

        score -= self.saccade_count * 0.5

        if self.fixation_count > 0:

            average_fixation = (

                self.total_fixation_time /

                self.fixation_count

            )

            if average_fixation > 0.8:

                score -= 10

        if score < 0:

            score = 0

        if score > 100:

            score = 100

        self.attention_score = round(score, 1)

        return self.attention_score
        # =====================================================
    # MASTER UPDATE
    # =====================================================

    def update(

        self,

        gaze_result,

        is_fixation,

        is_saccade

    ):

        self.update_time()

        self.count_direction(

            gaze_result["direction"],

            gaze_result["vertical"]

        )

        self.detect_direction_change(

            gaze_result["direction"]

        )

        self.detect_regression(

            gaze_result["direction"]

        )

        self.update_fixation(

            is_fixation

        )

        self.update_saccade(

            is_saccade

        )

        self.calculate_reading_speed()

        self.calculate_attention()

    # =====================================================
    # RESET SESSION
    # =====================================================

    def reset(self):

        self.__init__()

    # =====================================================
    # RESULTS
    # =====================================================

    def get_results(self):

        average_fixation = 0

        if self.fixation_count > 0:

            average_fixation = (

                self.total_fixation_time /

                self.fixation_count

            )

        return {

            "reading_time":

                round(

                    self.reading_time,

                    2

                ),

            "reading_speed":

                round(

                    self.reading_speed,

                    2

                ),

            "attention_score":

                self.attention_score,

            "fixation_count":

                self.fixation_count,

            "average_fixation":

                round(

                    average_fixation,

                    3

                ),

            "total_fixation_time":

                round(

                    self.total_fixation_time,

                    2

                ),

            "current_fixation_time":

                round(

                    self.current_fixation_time,

                    2

                ),

            "saccade_count":

                self.saccade_count,

            "regression_count":

                self.regression_count,

            "direction_changes":

                self.direction_changes,

            "left_count":

                self.left_count,

            "right_count":

                self.right_count,

            "center_count":

                self.center_count,

            "up_count":

                self.up_count,

            "down_count":

                self.down_count

        }