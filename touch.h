#ifndef TOUCH_MANAGER_H
#define TOUCH_MANAGER_H

#include <Arduino.h>
#include <XPT2046_Touchscreen.h>
#include <TFT_eSPI.h>

extern XPT2046_Touchscreen touch;
extern TFT_eSPI tft;

void touchInit();
void processWriting();
// Starts writing session
void processWriting();
void resetWritingSession();
bool processReadingSelection();
#endif