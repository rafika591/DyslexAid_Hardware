from blink_detector import BlinkDetector


class BlinkProcessor:

    def __init__(self):

        self.detector = BlinkDetector()

    # ==========================================
    # PROCESS
    # ==========================================

    def process(self, leftEAR, rightEAR):

        return self.detector.update(
            leftEAR,
            rightEAR
        )

    # ==========================================
    # RESET
    # ==========================================

    def reset(self):

        self.detector = BlinkDetector()

    # ==========================================
    # RESULTS
    # ==========================================

    def get_results(self):

        return {
            "blink_count": self.detector.blink_count,
            "blink_rate": self.detector.blink_rate
        }