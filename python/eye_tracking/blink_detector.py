import time

class BlinkDetector:

    def __init__(self, threshold=0.22):

        self.threshold = threshold

        self.blink_count = 0

        self.blink_detected = False

        self.start_time = time.time()

        self.blink_rate = 0

    # ==========================================================
    # UPDATE
    # ==========================================================

    def update(self, leftEAR, rightEAR):

        left_open = leftEAR > self.threshold

        right_open = rightEAR > self.threshold

        # ------------------------------------------
        # Blink Detection
        # ------------------------------------------

        if not left_open and not right_open:

            if not self.blink_detected:

                self.blink_count += 1

                self.blink_detected = True

        else:

            self.blink_detected = False

        # ------------------------------------------
        # Blink Rate
        # ------------------------------------------

        elapsed = time.time() - self.start_time

        if elapsed > 0:

            self.blink_rate = (

                self.blink_count / elapsed

            ) * 60

        return {

            "left_open": left_open,

            "right_open": right_open,

            "blink_count": self.blink_count,

            "blink_rate": self.blink_rate

        }