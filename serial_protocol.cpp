#include "serial_protocol.h"
#include "config.h"

void sendSessionStart(
  uint32_t sessionID,
  const String &userID,
  uint8_t sentenceID) {
  Serial.println();

  Serial.println("SESSION_START");

  Serial.print("SESSION_ID,");

  Serial.println(sessionID);

  Serial.print("USER_ID,");

  Serial.println(userID);

  Serial.print("SENTENCE_ID,");

  Serial.println(sentenceID);

  Serial.print("FIRMWARE,");

  Serial.println(PROJECT_VERSION);

  Serial.print("START_TIME,");

  Serial.println(millis());
}

void sendAudioPacket(unsigned long t, int level) {
  Serial.print("AUDIO,");

  Serial.print(t);

  Serial.print(",");

  Serial.println(level);
}

void sendTouchPacket(unsigned long t, int x, int y) {
  Serial.print("TOUCH,");

  Serial.print(t);

  Serial.print(",");

  Serial.print(x);

  Serial.print(",");

  Serial.println(y);
}

void sendSessionEnd() {
  Serial.print("END_TIME,");

  Serial.println(millis());

  Serial.println("SESSION_END");

  Serial.println();
}
//------------------------------------------
// Reading Mode
//------------------------------------------

void sendReadingMode(bool voiceMode) {
  if (voiceMode) {
    Serial.println("READING_MODE,VOICE");
  } else {
    Serial.println("READING_MODE,SKIP");
  }
}

//------------------------------------------
// Writing Start
//------------------------------------------

void sendWritingStart() {
  Serial.println("WRITING_START");
}
//------------------------------------------
// Stroke Start
//------------------------------------------

void sendStrokeStart(uint32_t stroke) {
  Serial.print("STROKE_START,");

  Serial.println(stroke);
}
//------------------------------------------
// Stroke End
//------------------------------------------

void sendStrokeEnd(uint32_t stroke) {
  Serial.print("STROKE_END,");

  Serial.println(stroke);
}
//------------------------------------------
// Writing Summary
//------------------------------------------

void sendWritingSummary(
  uint32_t duration,
  uint32_t touches,
  uint32_t strokes) {
  Serial.println("SUMMARY");

  Serial.print("DURATION,");

  Serial.println(duration);

  Serial.print("TOUCHES,");

  Serial.println(touches);

  Serial.print("STROKES,");

  Serial.println(strokes);

  if (strokes > 0) {
    Serial.print("AVG_TOUCH_PER_STROKE,");

    Serial.println(
      (float)touches / strokes);
  }
}

//----------------------------------------------------
// Sentence Information
//----------------------------------------------------

//----------------------------------------------------
// Sentence Information
//----------------------------------------------------

void sendSentenceInfo(
  uint8_t sentenceID,
  const String &sentence) {
  Serial.print("SENTENCE_ID,");
  Serial.println(sentenceID);

  Serial.print("TARGET_TEXT,");
  Serial.println(sentence);

  //--------------------------------------
  // Character Count
  //--------------------------------------

  int charCount = sentence.length();

  //--------------------------------------
  // Word Count
  //--------------------------------------

  int wordCount = 1;

  for (int i = 0; i < charCount; i++) {
    if (sentence[i] == ' ')
      wordCount++;
  }

  //--------------------------------------
  // Average Word Length
  //--------------------------------------

  float avgWordLength =
    (float)charCount / wordCount;

  //--------------------------------------
  //--------------------------------------
  // Longest / Shortest Word
  //--------------------------------------

  int longestWord = 0;
  int shortestWord = 100;

  int currentLength = 0;

  for (int i = 0; i <= charCount; i++) {
    if (i == charCount || sentence[i] == ' ') {
      if (currentLength > longestWord)
        longestWord = currentLength;

      if (currentLength < shortestWord)
        shortestWord = currentLength;

      currentLength = 0;
    } else {
      currentLength++;
    }
  }
  //--------------------------------------
  // Estimated Reading Time
  //--------------------------------------

  int estimatedTime =
    wordCount * 400;

  Serial.print("EST_READING_TIME_MS,");
  Serial.println(estimatedTime);

  //--------------------------------------
  // Difficulty
  //--------------------------------------

  String difficulty;

  if (wordCount <= 5) {
    difficulty = "EASY";
  } else if (wordCount <= 10) {
    difficulty = "MEDIUM";
  } else {
    difficulty = "HARD";
  }

  Serial.print("DIFFICULTY,");
  Serial.println(difficulty);

  Serial.print("WORD_COUNT,");
  Serial.println(wordCount);

  Serial.print("CHAR_COUNT,");
  Serial.println(charCount);

  Serial.print("AVG_WORD_LENGTH,");
  Serial.println(avgWordLength, 2);

  Serial.print("LONGEST_WORD,");
  Serial.println(longestWord);

  Serial.print("SHORTEST_WORD,");
  Serial.println(shortestWord);
  Serial.println();
}

//----------------------------------------------------
// Generic Events
//----------------------------------------------------

void sendEvent(
  const String &eventName) {
  Serial.println(eventName);
}

//----------------------------------------------------
// Timestamp Event
//----------------------------------------------------

void sendTimestampEvent(
  const String &eventName) {
  Serial.print("TIME,");

  Serial.print(millis());

  Serial.print(",");

  Serial.println(eventName);
}