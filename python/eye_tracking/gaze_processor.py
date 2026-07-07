from gaze_tracker import GazeTracker


class GazeProcessor:

    def __init__(self):

        self.gaze = GazeTracker()

        self.LEFT_CORNER = 33
        self.RIGHT_CORNER = 133
        self.UPPER = 159
        self.LOWER = 145

        self.LEFT_IRIS = [468,469,470,471]

        self.previous_iris = None

    def point(self,lm,w,h):
        return (int(lm.x*w), int(lm.y*h))

    def process(self,face,w,h):

        left_corner = self.point(face[self.LEFT_CORNER],w,h)
        right_corner = self.point(face[self.RIGHT_CORNER],w,h)

        upper = self.point(face[self.UPPER],w,h)
        lower = self.point(face[self.LOWER],w,h)

        iris_points = [self.point(face[i],w,h) for i in self.LEFT_IRIS]

        result = self.gaze.update(
            left_corner,
            right_corner,
            upper,
            lower,
            iris_points
        )

        iris = result["iris_center"]

        if self.previous_iris is None:
            self.previous_iris = iris

        is_fixation = self.gaze.detect_fixation(
            self.previous_iris,
            iris
        )

        is_saccade = self.gaze.detect_saccade(
            self.previous_iris,
            iris
        )

        self.previous_iris = iris

        return {

            "direction": result["horizontal"],

            "vertical": result["vertical"],

            "horizontal_ratio": result["horizontal_ratio"],

            "vertical_ratio": result["vertical_ratio"],

            "confidence": self.gaze.confidence(),

            "iris_center": iris,

            "is_fixation": is_fixation,

            "is_saccade": is_saccade

        }