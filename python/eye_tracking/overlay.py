import cv2


class Overlay:

    def __init__(self):

        self.font = cv2.FONT_HERSHEY_SIMPLEX

        self.small = 0.60

        self.medium = 0.75

        self.large = 1.0

        self.thickness = 2

        # ==========================================
        # COLORS
        # ==========================================

        self.GREEN = (0,255,0)

        self.RED = (0,0,255)

        self.BLUE = (255,0,0)

        self.YELLOW = (0,255,255)

        self.WHITE = (255,255,255)

        self.CYAN = (255,255,0)

        self.ORANGE = (0,165,255)

    # =====================================================
    # SIMPLE TEXT
    # =====================================================

    def text(

        self,

        frame,

        message,

        x,

        y,

        color=None,

        scale=None

    ):

        if color is None:

            color = self.WHITE

        if scale is None:

            scale = self.small

        cv2.putText(

            frame,

            str(message),

            (x,y),

            self.font,

            scale,

            color,

            self.thickness

        )

    # =====================================================
    # POINT
    # =====================================================

    def point(

        self,

        frame,

        x,

        y,

        color=None,

        radius=3

    ):

        if color is None:

            color = self.GREEN

        cv2.circle(

            frame,

            (int(x),int(y)),

            radius,

            color,

            -1

        )

    # =====================================================
    # LINE
    # =====================================================

    def line(

        self,

        frame,

        p1,

        p2,

        color=None,

        thickness=2

    ):

        if color is None:

            color = self.CYAN

        cv2.line(

            frame,

            p1,

            p2,

            color,

            thickness

        )

    # =====================================================
    # RECTANGLE
    # =====================================================

    def rectangle(

        self,

        frame,

        x,

        y,

        w,

        h,

        color=None

    ):

        if color is None:

            color = self.GREEN

        cv2.rectangle(

            frame,

            (x,y),

            (x+w,y+h),

            color,

            2

        )
            # =====================================================
    # EAR INFORMATION
    # =====================================================

    def draw_ear(

        self,

        frame,

        leftEAR,

        rightEAR,

        avgEAR

    ):

        self.text(

            frame,

            f"LEFT EAR : {leftEAR:.3f}",

            20,

            40,

            self.YELLOW

        )

        self.text(

            frame,

            f"RIGHT EAR : {rightEAR:.3f}",

            20,

            70,

            self.YELLOW

        )

        self.text(

            frame,

            f"AVG EAR : {avgEAR:.3f}",

            20,

            100,

            self.CYAN

        )

    # =====================================================
    # BLINK INFORMATION
    # =====================================================

    def draw_blink(

        self,

        frame,

        blink_count,

        blink_rate

    ):

        self.text(

            frame,

            f"BLINKS : {blink_count}",

            20,

            140,

            self.GREEN

        )

        self.text(

            frame,

            f"BLINK RATE : {blink_rate:.2f}",

            20,

            170,

            self.GREEN

        )

    # =====================================================
    # EYE STATE
    # =====================================================

    def draw_eye_state(

        self,

        frame,

        left_open,

        right_open

    ):

        left = "OPEN" if left_open else "CLOSED"

        right = "OPEN" if right_open else "CLOSED"

        self.text(

            frame,

            f"LEFT : {left}",

            20,

            210,

            self.GREEN if left_open else self.RED

        )

        self.text(

            frame,

            f"RIGHT : {right}",

            20,

            240,

            self.GREEN if right_open else self.RED

        )

    # =====================================================
    # GAZE INFORMATION
    # =====================================================

    def draw_gaze(

        self,

        frame,

        horizontal,

        vertical,

        confidence

    ):

        self.text(

            frame,

            f"GAZE : {horizontal}",

            20,

            280,

            self.ORANGE

        )

        self.text(

            frame,

            f"VERTICAL : {vertical}",

            20,

            310,

            self.ORANGE

        )

        self.text(

            frame,

            f"CONFIDENCE : {confidence} %",

            20,

            340,

            self.CYAN

        )
            # =====================================================
    # READING INFORMATION
    # =====================================================

    def draw_reading(

        self,

        frame,

        reading_data

    ):

        self.text(

            frame,

            f"READING TIME : {reading_data['reading_time']:.2f}s",

            20,

            380,

            self.WHITE

        )

        self.text(

            frame,

            f"READING SPEED : {reading_data['reading_speed']:.2f}",

            20,

            410,

            self.WHITE

        )

        self.text(

            frame,

            f"ATTENTION : {reading_data['attention_score']:.1f}%",

            20,

            440,

            self.GREEN if reading_data["attention_score"] >= 70 else self.RED

        )

        self.text(

            frame,

            f"FIXATIONS : {reading_data['fixation_count']}",

            20,

            470,

            self.YELLOW

        )

        self.text(

            frame,

            f"SACCADES : {reading_data['saccade_count']}",

            20,

            500,

            self.YELLOW

        )

        self.text(

            frame,

            f"REGRESSIONS : {reading_data['regression_count']}",

            20,

            530,

            self.YELLOW

        )

    # =====================================================
    # FPS
    # =====================================================

    def draw_fps(

        self,

        frame,

        fps

    ):

        self.text(

            frame,

            f"FPS : {fps:.1f}",

            900,

            40,

            self.CYAN

        )

    # =====================================================
    # FACE STATUS
    # =====================================================

    def draw_face_status(

        self,

        frame,

        detected

    ):

        if detected:

            message = "FACE DETECTED"

            color = self.GREEN

        else:

            message = "NO FACE"

            color = self.RED

        self.text(

            frame,

            message,

            900,

            70,

            color

        )

    # =====================================================
    # COMPLETE DASHBOARD
    # =====================================================

    def draw_dashboard(

        self,

        frame,

        leftEAR,

        rightEAR,

        avgEAR,

        blink_count,

        blink_rate,

        left_open,

        right_open,

        gaze_data,

        reading_data,

        fps,

        face_detected

    ):

        self.draw_ear(

            frame,

            leftEAR,

            rightEAR,

            avgEAR

        )

        self.draw_blink(

            frame,

            blink_count,

            blink_rate

        )

        self.draw_eye_state(

            frame,

            left_open,

            right_open

        )

        self.draw_gaze(

            frame,

            gaze_data["direction"],

            gaze_data["vertical"],

            gaze_data["confidence"]

        )

        self.draw_reading(

            frame,

            reading_data

        )

        self.draw_fps(

            frame,

            fps

        )

        self.draw_face_status(

            frame,

            face_detected

        )