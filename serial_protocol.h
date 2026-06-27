#ifndef SERIAL_PROTOCOL_H
#define SERIAL_PROTOCOL_H

#include <Arduino.h>

void sendSessionStart(
  uint32_t sessionID,
  const String &userID,
  uint8_t sentenceID);
void sendWritingStart();

void sendWritingSummary(
  uint32_t duration,
  uint32_t touches,
  uint32_t strokes);

void sendStrokeStart(uint32_t stroke);

void sendStrokeEnd(uint32_t stroke);

void sendReadingMode(bool voiceMode);

void sendSentenceInfo(
  uint8_t sentenceID,
  const String &sentence);

void sendEvent(
  const String &eventName);

void sendAudioPacket(unsigned long t, int level);

void sendTouchPacket(unsigned long t, int x, int y);

void sendTimestampEvent(
  const String &eventName);

void sendSessionEnd();

#endif