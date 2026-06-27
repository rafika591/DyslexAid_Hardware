#include "display.h"
#include "config.h"
//==========================================
// Display Initialization
//==========================================

void displayInit() {
  tft.init();

  tft.setRotation(1);

  tft.fillScreen(TFT_BLACK);

  tft.setTextWrap(true);
}

//==========================================
// Welcome
//==========================================

void showWelcomeScreen() {
  tft.fillScreen(TFT_BLACK);

  tft.setTextColor(TFT_CYAN, TFT_BLACK);

  tft.setTextSize(3);

  tft.drawCentreString("DyslexAid", 120, 30, 2);

  tft.setTextColor(TFT_WHITE, TFT_BLACK);

  tft.setTextSize(2);

  tft.drawCentreString("Reading Assessment", 120, 90, 2);

  tft.drawCentreString("Initializing...", 120, 180, 2);
}

//==========================================
// Sentence
//==========================================

void showSentenceScreen(
    uint8_t sentenceNo,
    const String &sentence)
{
    tft.fillScreen(TFT_BLACK);

    //----------------------------------
    // Title
    //----------------------------------

    tft.setTextColor(TFT_YELLOW, TFT_BLACK);
    tft.setTextSize(2);

    String title = "Sentence ";

    if(sentenceNo < 10)
        title += "0";

    title += String(sentenceNo);

    tft.drawCentreString(
        title,
        160,
        8,
        2
    );

    //----------------------------------

    tft.drawFastHLine(
        0,
        32,
        320,
        TFT_BLUE
    );

    //----------------------------------
    // Sentence
    //----------------------------------

    tft.setCursor(
        15,
        55
    );

    tft.setTextColor(
        TFT_WHITE,
        TFT_BLACK
    );

    tft.setTextSize(2);

    tft.println(sentence);

    //----------------------------------

    tft.setTextColor(
        TFT_GREEN,
        TFT_BLACK
    );

    tft.drawCentreString(
        "Read Carefully",
        160,
        210,
        2
    );
}
//--------------------------------------------------
// Progress Bar
//--------------------------------------------------

void drawProgressBar(
  uint8_t current,
  uint8_t total) {
  //-----------------------
  // Progress Text
  //-----------------------

  String txt =
    String(current) + "/" + String(total);

  tft.setTextColor(
    TFT_WHITE,
    TFT_BLACK);

  tft.drawCentreString(
    txt,
    160,
    145,
    2);

  //-----------------------
  // Outline
  //-----------------------

  tft.drawRect(
    40,
    170,
    240,
    12,
    TFT_WHITE);

  //-----------------------
  // Filled Bar
  //-----------------------

  int width =
    map(
      current,
      0,
      total,
      0,
      238);

  tft.fillRect(
    41,
    171,
    width,
    10,
    TFT_GREEN);
}
//==========================================
// Reading
//==========================================

void showReadingScreen(
  const String &sentence,
  uint8_t sentenceNo) {
  tft.fillScreen(TFT_BLACK);

  //-----------------------
  // TITLE
  //-----------------------

  tft.setTextColor(TFT_GREEN, TFT_BLACK);
  tft.setTextSize(2);

  tft.drawCentreString(
    "READ ALOUD",
    160,
    8,
    2);

  tft.drawFastHLine(
    0,
    32,
    320,
    TFT_GREEN);

  //-----------------------
  // SENTENCE
  //-----------------------

  tft.setCursor(10, 45);

  tft.setTextColor(
    TFT_WHITE,
    TFT_BLACK);

  tft.println(sentence);

  //-----------------------
  // PROGRESS
  //-----------------------

  drawProgressBar(
    sentenceNo + 1,
    TOTAL_SENTENCES);

  //-----------------------
  // BUTTONS
  //-----------------------

  drawReadingButtons();
}


void drawReadingButtons() {
  //-----------------------
  // SKIP
  //-----------------------

  tft.fillRoundRect(
    20,
    195,
    110,
    35,
    6,
    TFT_ORANGE);

  tft.setTextColor(
    TFT_BLACK,
    TFT_ORANGE);

  tft.drawCentreString(
    "SKIP",
    75,
    205,
    2);

  //-----------------------
  // START
  //-----------------------

  tft.fillRoundRect(
    190,
    195,
    110,
    35,
    6,
    TFT_GREEN);

  tft.setTextColor(
    TFT_BLACK,
    TFT_GREEN);

  tft.drawCentreString(
    "START",
    245,
    205,
    2);
}
//==========================================
// Writing
//==========================================

void showWritingScreen() {
  tft.fillScreen(TFT_WHITE);

  tft.setTextColor(TFT_BLACK, TFT_WHITE);
  tft.setTextSize(2);

  tft.drawString("Write the sentence", 10, 5, 2);

  tft.drawFastHLine(0, 28, 320, TFT_BLACK);

  drawWritingButtons();
}

void drawWritingButtons() {
  // CLEAR

  tft.fillRoundRect(
    10,
    200,
    90,
    30,
    5,
    TFT_RED);

  tft.setTextColor(TFT_WHITE, TFT_RED);

  tft.drawCentreString(
    "CLEAR",
    55,
    208,
    2);

  // DONE

  tft.fillRoundRect(
    220,
    200,
    90,
    30,
    5,
    TFT_GREEN);

  tft.setTextColor(TFT_WHITE, TFT_GREEN);

  tft.drawCentreString(
    "DONE",
    265,
    208,
    2);
}

void clearWritingCanvas() {
  tft.fillRect(
    0,
    30,
    320,
    165,
    TFT_WHITE);

  drawWritingButtons();
}

bool isDoneButton(int x, int y) {
  return (
    x >= 220 && x <= 310 && y >= 200 && y <= 230);
}

bool isClearButton(int x, int y) {
  return (
    x >= 10 && x <= 100 && y >= 200 && y <= 230);
}

bool isSkipButton(int x, int y) {
  return (
    x >= 10 && x <= 100 && y >= 200 && y <= 230);
}

bool isStartReadingButton(int x, int y) {
  return (
    x >= 170 && x <= 310 && y >= 200 && y <= 230);
}
//==========================================
// Saving
//==========================================
//==========================================
// Saving Screen
//==========================================

void showSavingScreen() {
  tft.fillScreen(TFT_BLACK);

  tft.setTextColor(TFT_GREEN, TFT_BLACK);

  tft.setTextSize(2);

  tft.drawCentreString(
    "Saving...",
    120,
    100,
    2);

  tft.setTextColor(TFT_WHITE, TFT_BLACK);

  tft.drawCentreString(
    "Please Wait",
    120,
    140,
    2);
}

void showFinishedScreen(
  uint32_t totalTime,
  uint32_t totalTouches,
  uint32_t totalStrokes) {
  tft.fillScreen(TFT_BLACK);

  tft.setTextColor(TFT_CYAN, TFT_BLACK);
  tft.setTextSize(2);

  tft.drawCentreString(
    "Assessment Complete",
    120,
    10,
    2);

  tft.drawFastHLine(
    0,
    35,
    240,
    TFT_CYAN);

  tft.setTextColor(
    TFT_WHITE,
    TFT_BLACK);

  tft.drawString(
    "Sentences :",
    10,
    60,
    2);

  tft.drawNumber(
    TOTAL_SENTENCES,
    150,
    60,
    2);

  tft.drawString(
    "Touches :",
    10,
    90,
    2);

  tft.drawNumber(
    totalTouches,
    150,
    90,
    2);

  tft.drawString(
    "Strokes :",
    10,
    120,
    2);

  tft.drawNumber(
    totalStrokes,
    150,
    120,
    2);

  tft.drawString(
    "Time(ms):",
    10,
    150,
    2);

  tft.drawNumber(
    totalTime,
    150,
    150,
    2);

  tft.setTextColor(
    TFT_GREEN,
    TFT_BLACK);

  tft.drawCentreString(
    "Ready for Python",
    120,
    210,
    2);
}