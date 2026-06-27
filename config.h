#ifndef CONFIG_H
#define CONFIG_H

#include <Arduino.h>

//========================
// DISPLAY
//========================

#define SCREEN_WIDTH   240
#define SCREEN_HEIGHT  320
#define MAX_READING_TIME 15000

#define SILENCE_TIMEOUT 2000
//----------------------------------
// Assessment
//----------------------------------

#define TOTAL_SENTENCES 120
//========================
// TOUCH
//========================

#define TOUCH_CS   21
#define TOUCH_IRQ  22

//========================
// MICROPHONE
//========================

#define MIC_PIN 34

//========================
// VIBRATION
//========================

#define VIBRATION_PIN 25

//========================
// AUDIO
//========================

#define AUDIO_SAMPLE_WINDOW 50

#define AUDIO_THRESHOLD 2500

//========================
// WRITING
//========================

#define TOUCH_TIMEOUT 5000
#define TOUCH_REFRESH_DELAY 5
//========================
// SERIAL
//========================

#define SERIAL_BAUDRATE 115200
#define DRAW_RADIUS 3

#define TS_MIN_X 200
#define TS_MAX_X 3900

#define TS_MIN_Y 200
#define TS_MAX_Y 3900
//--------------------------------------------------
// Firmware Information
//--------------------------------------------------

#define PROJECT_NAME        "DyslexAid"

#define PROJECT_VERSION     "Rev2.0"

#define AUTHOR_NAME         "Rajat Chandak"

#define MAX_SENTENCES       20


#endif