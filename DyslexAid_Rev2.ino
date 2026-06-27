#include <SPI.h>
#include <TFT_eSPI.h>
#include <XPT2046_Touchscreen.h>

#include "config.h"
#include "sentences.h"
#include "display.h"
#include "touch.h"
#include "microphone.h"
#include "serial_protocol.h"
#include "sentence_manager.h"
//======================================================
// OBJECTS
//======================================================

TFT_eSPI tft = TFT_eSPI();

XPT2046_Touchscreen touch(TOUCH_CS);

//======================================================
// STATES
//======================================================

enum AppState {
  BOOT,

  WELCOME,

  SHOW_SENTENCE,

  READING,

  WRITING,

  SAVE_DATA,

  FINISHED
};

AppState state = BOOT;

//======================================================
// GLOBALS
//======================================================

//==========================================
// SESSION INFO
//==========================================

uint32_t sessionID = 1;
uint32_t assessmentTouches = 0;

uint32_t assessmentStrokes = 0;

uint32_t assessmentTime = 0;
String userID = "USER001";

//======================================================
// SETUP
//======================================================

void setup() {
  Serial.begin(SERIAL_BAUDRATE);

  pinMode(VIBRATION_PIN, OUTPUT);

  digitalWrite(VIBRATION_PIN, LOW);

  microphoneInit();

  displayInit();

  touchInit();

  sentenceInit();

  Serial.println();

  Serial.println(PROJECT_NAME);

  Serial.print("Firmware ");

  Serial.println(PROJECT_VERSION);

  state = WELCOME;
}

//======================================================
// LOOP
//======================================================

void loop() {
  switch (state) {

    case WELCOME:

      showWelcomeScreen();

      delay(2000);

      state = SHOW_SENTENCE;

      break;

      //------------------------------------------------

    case SHOW_SENTENCE:

      showSentenceScreen(
        getCurrentSentenceID(),
        getCurrentSentence());
      delay(4000);

      state = READING;

      break;

    case READING:
      {
        sendSessionStart(
          sessionID,
          userID,
          getCurrentSentenceID());

        sendSentenceInfo(
          getCurrentSentenceID(),
          getCurrentSentence());
          
        showReadingScreen(
          getCurrentSentence(),
          getCurrentSentenceID());
        bool startVoice = processReadingSelection();

        if (startVoice) {
          processReading();
        }

        state = WRITING;
      }
      break;


    case WRITING:

      processWriting();

      sendSessionEnd();

      sessionID++;

      if (nextSentence()) {
        state = SHOW_SENTENCE;
      } else {
        state = FINISHED;
      }

      break;
      //------------------------------------------------

    case FINISHED:
      {
        showSavingScreen();

        delay(1000);

        showFinishedScreen(
          assessmentTime,
          assessmentTouches,
          assessmentStrokes);

        while (true)
          ;
      }
      break;

    default:

      break;
  }
}