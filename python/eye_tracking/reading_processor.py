from reading_tracker import ReadingTracker


class ReadingProcessor:

    def __init__(self):

        self.reader = ReadingTracker()

    # ==========================================
    # UPDATE
    # ==========================================

    def process(

        self,

        gaze_data,

        is_fixation,

        is_saccade

    ):

        self.reader.update(

            gaze_data,

            is_fixation,

            is_saccade

        )

        return self.reader.get_results()

    # ==========================================
    # RESET SESSION
    # ==========================================

    def reset(self):

        self.reader.reset()

    # ==========================================
    # RESULTS
    # ==========================================

    def get_results(self):

        return self.reader.get_results()