import os
from config import SERIAL_PORT
from config import BAUD_RATE

from serial_listener import SerialListener
from recorder import AudioRecorder
from stroke_capture import StrokeCapture
from csv_manager import CSVManager
from speech_pipeline import process_speech
from report_printer import (
    print_speech_report,
    print_handwriting_report,
)
from handwriting_pipeline import process_handwriting
from session_manager import SessionManager


# --------------------------------------------------
# Objects
# --------------------------------------------------

listener = SerialListener(
    SERIAL_PORT,
    BAUD_RATE,
)

recorder = AudioRecorder()

capture = StrokeCapture()

csv_manager = CSVManager()

session = SessionManager()

#sentence_manager = SentenceManager()

os.makedirs(
    "handwriting",
    exist_ok=True
)

#current_sentence = sentence_manager.get_current_sentence()

#current_target_text = sentence_manager.get_current_text()
current_target_text = ""
current_sentence_number = 1
# --------------------------------------------------
# Session Information
# --------------------------------------------------

session_id = 1

user_id = "USER001"

print()
print("Waiting for ESP32...")
print()
writing_processed = False
# --------------------------------------------------
# Main Loop
# --------------------------------------------------

while True:

    line = listener.read_line()
    #print(f"[{line}]")
    # --------------------------------------------------
    # Target Sentence
    # --------------------------------------------------

    if line.startswith("TARGET_TEXT,"):

        current_target_text = line.replace(
            "TARGET_TEXT,",
            ""
        ).strip()

        print()
        print("TARGET SENTENCE:")
        print(current_target_text)
        print()

    # --------------------------------------------------
    # Handwriting Points
    # --------------------------------------------------

    elif line.startswith("TOUCH,"):
    
     _, timestamp, x, y = line.split(",")

     capture.add_point(
        int(x),
        int(y),
    )

    # --------------------------------------------------
    # Stroke End
    # --------------------------------------------------

    elif line.startswith("STROKE_END"):
    
       capture.end_stroke()

        # --------------------------------------------------
    # Writing Finished
    # --------------------------------------------------

    elif line.strip() == "WRITING_END":
        if writing_processed:
            continue

        writing_processed = True

    
        print("Number of strokes:", len(capture.get_strokes()))

        filename = (
        f"handwriting/sentence_{current_sentence_number:02d}.png"
    )

        hand_result = process_handwriting(
        capture.get_strokes(),
        current_target_text,
        filename,)

        session.data["handwriting_text"] = hand_result["ocr_text"]
        session.data["handwriting_accuracy"] = hand_result["accuracy"]
        session.data["handwriting_wer"] = hand_result["wer"]

        print_handwriting_report(hand_result)

        

        print("Rendering handwriting image...")
        
    # --------------------------------------------------
    # Voice Recording Start
    # --------------------------------------------------

    elif "VOICE_START" in line:

        print("Recording Started")

        recorder.start(
            "recordings/voice_001.wav"
        )

    # --------------------------------------------------
    # Voice Recording End
    # --------------------------------------------------

    elif "VOICE_END" in line:
    
        recorder.stop()

        print("Recording Saved")

        print("Running Whisper...")

        speech_result = process_speech(
        "recordings/voice_001.wav",
        current_target_text,)

        session.data["speech_text"] = speech_result["speech_text"]
        session.data["speech_accuracy"] = speech_result["accuracy"]
        session.data["speech_wer"] = speech_result["wer"]

        print_speech_report(speech_result)
    
    # --------------------------------------------------
    # Reading Delay
    # --------------------------------------------------

    elif line.startswith("READING_DELAY_MS"):

        session.data["reading_delay"] = int(line.split(",")[1])
        print("Reading Delay:", session.data["reading_delay"])
    # --------------------------------------------------
    # Voice Duration
    # --------------------------------------------------

    elif line.startswith("VOICE_DURATION_MS"):

        session.data["voice_duration"] = int(line.split(",")[1])
        print("Voice Duration:", session.data["voice_duration"])
    # --------------------------------------------------
    # Audio Peak
    # --------------------------------------------------

    elif line.startswith("AUDIO_PEAK"):

        session.data["audio_peak"] = int(line.split(",")[1])
        print("Audio Peak:", session.data["audio_peak"])
    # --------------------------------------------------
    # Audio Average
    # --------------------------------------------------

    elif line.startswith("AUDIO_AVERAGE"):

        session.data["audio_average"] = int(line.split(",")[1])
        print("Audio Average:", session.data["audio_average"])
    # --------------------------------------------------
    # Writing Duration
    # --------------------------------------------------

    elif line.startswith("DURATION"):

        session.data["writing_duration"] = int(
            line.split(",")[1]
        )
        print("Writing Duration:", session.data["writing_duration"])
    # --------------------------------------------------
    # Touch Count
    # --------------------------------------------------

    elif line.startswith("TOUCHES"):

        session.data["touch_count"] = int(
            line.split(",")[1]
        )
        print("Touch Count:", session.data["touch_count"])
    # --------------------------------------------------
    # Stroke Count
    # --------------------------------------------------

    elif line.startswith("STROKES"):

        session.data["stroke_count"] = int(
            line.split(",")[1]
        )
        print("Stroke Count:", session.data["stroke_count"])

    # --------------------------------------------------
    # Session Finished
    # --------------------------------------------------

    elif line.startswith("SESSION_END"):

        csv_manager.append(

            session_id,

            user_id,

            current_sentence_number,

            current_target_text,

            session.data["speech_text"],

            session.data["speech_accuracy"],

            session.data["speech_wer"],

            session.data["voice_duration"],

            session.data["reading_delay"],

            session.data["audio_peak"],

            session.data["audio_average"],

            session.data["handwriting_text"],

            session.data["handwriting_accuracy"],

            session.data["handwriting_wer"],

            session.data["writing_duration"],

            session.data["touch_count"],

            session.data["stroke_count"],

        )

        print()
        print("✓ Assessment Saved")
        print()

        current_sentence_number += 1
        capture.clear()

        session.reset()
        writing_processed = False
    
    # --------------------------------------------------
    # Other Serial Data
    # --------------------------------------------------

    else:

        print(line)