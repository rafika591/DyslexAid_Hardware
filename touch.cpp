#include "touch.h"
#include "config.h"
#include "display.h"
#include "serial_protocol.h"
//------------------------------------------
// Calibration Values
//------------------------------------------
//------------------------------------------
uint32_t touchPoints = 0;
//------------------------------------------
// Smooth Drawing
//------------------------------------------

int lastX = -1;
int lastY = -1;

bool penDown = false;
uint32_t strokeID = 0;

bool strokeStarted = false;

uint32_t writingStartTime = 0;
uint32_t writingEndTime = 0;

uint32_t writingDuration = 0;

void touchInit()
{
  touch.begin();
  touch.setRotation(1);
}

//------------------------------------------
void resetWritingSession()
{
  touchPoints = 0;

  strokeID = 0;

  penDown = false;

  strokeStarted = false;

  lastX = -1;

  lastY = -1;

  writingStartTime = millis();
}
//--------------------------------------------------
// Reading Selection
//--------------------------------------------------

bool processReadingSelection()
{
  while (true)
  {
    if (touch.touched())
    {
      TS_Point p = touch.getPoint();

      int x = map(p.x, TS_MIN_X, TS_MAX_X, 0, 320);
      int y = map(p.y, TS_MIN_Y, TS_MAX_Y, 0, 240);

      x = constrain(x, 0, 319);
      y = constrain(y, 0, 239);

      //----------------------------------
      // SKIP
      //----------------------------------

      if (isSkipButton(x, y))
      {
        sendReadingMode(false);

        delay(300);

        return false;
      }

      //----------------------------------
      // START READING
      //----------------------------------

      if (isStartReadingButton(x, y))
      {
        sendReadingMode(true);

        delay(300);

        return true;
      }
    }

    delay(10);
  }
}

void processWriting()
{
  showWritingScreen();
  resetWritingSession();
  sendWritingStart();
  bool writingFinished = false;

  while (!writingFinished)
  {
    if (touch.touched())
    {
      TS_Point p = touch.getPoint();

      int x = map(p.x, TS_MIN_X, TS_MAX_X, 0, 320);
      int y = map(p.y, TS_MIN_Y, TS_MAX_Y, 0, 240);
      x = constrain(x, 0, 319);
      y = constrain(y, 0, 239);

      //-------------------------------------------------
      // DONE Button
      //-------------------------------------------------

      if (isDoneButton(x, y))
      {

        Serial.println("DEBUG : DONE BUTTON PRESSED");

        writingEndTime = millis();

        writingDuration = writingEndTime - writingStartTime;

        sendTimestampEvent("DONE_PRESSED");

        writingFinished = true;

        delay(300);

        continue;
      }

      //-------------------------------------------------
      // CLEAR Button
      //-------------------------------------------------

      if (isClearButton(x, y))
      {
        sendTimestampEvent("CLEAR_PRESSED");

        clearWritingCanvas();
        penDown = false;

        strokeStarted = false;

        lastX = -1;
        lastY = -1;
        continue;
      }

      //-------------------------------------------------
      // DRAW ONLY INSIDE DRAWING AREA
      //-------------------------------------------------

      if (y > 35 && y < 195)
      {
        if (!penDown)
        {
          penDown = true;

          strokeStarted = true;

          strokeID++;

          lastX = x;
          lastY = y;

          sendStrokeStart(strokeID);
        }

        tft.drawLine(
            lastX,
            lastY,
            x,
            y,
            TFT_BLACK);
        touchPoints++;
        lastX = x;
        lastY = y;

        sendTouchPacket(
            millis(),
            x,
            y);
        Serial.print("POINT,");

        Serial.print(x);

        Serial.print(",");

        Serial.println(y);
      }
    }
    if (!touch.touched())
    {

      if (penDown)
      {

        sendStrokeEnd(strokeID);

        Serial.println("STROKE_END");
      }

      penDown = false;

      strokeStarted = false;
    }
    delay(TOUCH_REFRESH_DELAY);
  }
  Serial.println("DEBUG : EXITED WHILE LOOP");
  sendTimestampEvent("WRITING_END");

  Serial.println("WRITING_END");

  Serial.println();

  sendWritingSummary(
      writingDuration,
      touchPoints,
      strokeID);

}