#ifndef DISPLAY_H
#define DISPLAY_H

#include <Arduino.h>
#include <TFT_eSPI.h>

extern TFT_eSPI tft;

//==============================
// Display Functions
//==============================

void displayInit();

void drawWritingButtons();

void clearWritingCanvas();

void drawReadingButtons();

void drawProgressBar(
    uint8_t current,
    uint8_t total
);

bool isStartReadingButton(int x,int y);

bool isSkipButton(int x,int y);

bool isDoneButton(int x,int y);

bool isClearButton(int x,int y);

void showWelcomeScreen();

void showSentenceScreen(uint8_t sentenceNo,
                        const String &sentence);

void showReadingScreen(
    const String &sentence,
    uint8_t sentenceNo
);

void showWritingScreen();

void showSavingScreen();

void showFinishedScreen(
    uint32_t totalTime,
    uint32_t totalTouches,
    uint32_t totalStrokes
);

#endif