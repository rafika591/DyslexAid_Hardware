import cv2
import time
import mediapipe as mp

from mediapipe.tasks.python import vision
from mediapipe.tasks.python import BaseOptions

from config import *
from eye_utils import calculate_ear

from blink_processor import BlinkProcessor
from gaze_processor import GazeProcessor
from reading_processor import ReadingProcessor
from overlay import Overlay

# ==========================================================
# INITIALIZE MODULES
# ==========================================================

blink_processor = BlinkProcessor()
gaze_processor = GazeProcessor()
reading_processor = ReadingProcessor()
overlay = Overlay()

# ==========================================================
# MEDIAPIPE FACELANDMARKER
# ==========================================================

options = vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=vision.RunningMode.IMAGE,
    num_faces=1,
    output_face_blendshapes=False,
    output_facial_transformation_matrixes=False
)

landmarker = vision.FaceLandmarker.create_from_options(options)

# ==========================================================
# CAMERA
# ==========================================================

camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH,1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT,720)

# ==========================================================
# FPS
# ==========================================================

prev_time = time.time()
fps = 0

# ==========================================================
# SESSION
# ==========================================================

print("="*60)
print("        DyslexAid Eye Tracking Started")
print("="*60)

# ==========================================================
# MAIN LOOP
# ==========================================================

while True:

    success, frame = camera.read()

    if not success:
        break

    frame = cv2.flip(frame,1)

    h,w,_ = frame.shape

    rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    result = landmarker.detect(mp_image)

    current = time.time()
    fps = 1/(current-prev_time)
    prev_time = current
    # ==========================================================
    # FACE DETECTED
    # ==========================================================

    if result.face_landmarks:

        face = result.face_landmarks[0]
        print("Landmarks =", len(face))

        # ==========================
        # DRAW LEFT EYE
        # ==========================

        for idx in LEFT_EYE:
            lm = face[idx]
            overlay.point(frame, lm.x*w, lm.y*h, overlay.GREEN)

        # ==========================
        # DRAW RIGHT EYE
        # ==========================

        for idx in RIGHT_EYE:
            lm = face[idx]
            overlay.point(frame, lm.x*w, lm.y*h, overlay.BLUE)

        # ==========================
        # LEFT EAR POINTS
        # ==========================

        left_points = [
            (int(face[i].x*w), int(face[i].y*h))
            for i in EAR_LEFT
        ]

        # ==========================
        # RIGHT EAR POINTS
        # ==========================

        right_points = [
            (int(face[i].x*w), int(face[i].y*h))
            for i in EAR_RIGHT
        ]

        # ==========================
        # EAR
        # ==========================

        leftEAR = calculate_ear(left_points)
        rightEAR = calculate_ear(right_points)
        avgEAR = (leftEAR + rightEAR) / 2

        # ==========================
        # BLINK PROCESSOR
        # ==========================

        blink_data = blink_processor.process(leftEAR, rightEAR)

        left_open = blink_data["left_open"]
        right_open = blink_data["right_open"]

        blink_count = blink_data["blink_count"]
        blink_rate = blink_data["blink_rate"]