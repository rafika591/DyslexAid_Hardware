#include "microphone.h"
#include "config.h"
#include "serial_protocol.h"
//------------------------------------
// Initialize Microphone
//------------------------------------

void microphoneInit() {
  pinMode(MIC_PIN, INPUT);

  analogReadResolution(12);
}

//------------------------------------
// Peak-to-Peak Audio Level
//------------------------------------

int getAudioLevel() {
  int signalMax = 0;
  int signalMin = 4095;

  unsigned long start = millis();

  while (millis() - start < AUDIO_SAMPLE_WINDOW) {
    int sample = analogRead(MIC_PIN);

    if (sample > signalMax)
      signalMax = sample;

    if (sample < signalMin)
      signalMin = sample;
  }

  return signalMax - signalMin;
}

//------------------------------------
// Voice Detection
//------------------------------------

bool voiceDetected() {
  return getAudioLevel() > AUDIO_THRESHOLD;
}
//------------------------------------
// Reading Engine
//------------------------------------

void processReading() {
  sendTimestampEvent("READ_START");
  //------------------------------------
  // Reading Metrics
  //------------------------------------

  unsigned long voiceStartTime = 0;

  unsigned long voiceEndTime = 0;

  long audioSum = 0;

  int audioSamples = 0;

  int audioPeak = 0;

  int audioMin = 4095;

  unsigned long readingStart = millis();
  unsigned long lastVoice = millis();

  bool started = false;

  while (true) {
    int level = getAudioLevel();
    audioSum += level;

    audioSamples++;

    if (level > audioPeak)
      audioPeak = level;

    if (level < audioMin)
      audioMin = level;

    if (level > AUDIO_THRESHOLD) {
      if (!started) {
        started = true;

        voiceStartTime = millis();

        sendTimestampEvent("VOICE_START");
      }

      lastVoice = millis();
      Serial.println("VOICE DETECTED");
      Serial.print("AUDIO,");
      Serial.println(level);
    }

    // Safety timeout (15 sec max)
    if (millis() - readingStart > MAX_READING_TIME) {
      sendTimestampEvent("TIMEOUT");
      break;
    }

    // 2 sec silence after voice
    if (started && millis() - lastVoice > SILENCE_TIMEOUT) {
      Serial.println("SILENCE DETECTED");
      voiceEndTime = millis();

      sendTimestampEvent("VOICE_END");
      break;
    }

    delay(20);
  }
//------------------------------------
// Reading Summary
//------------------------------------

Serial.println("READING_SUMMARY");

Serial.print("READING_DELAY_MS,");
Serial.println(
    voiceStartTime - readingStart
);

Serial.print("VOICE_DURATION_MS,");
Serial.println(
    voiceEndTime - voiceStartTime
);

Serial.print("SILENCE_DURATION_MS,");
Serial.println(
    millis() - lastVoice
);

Serial.print("AUDIO_PEAK,");
Serial.println(audioPeak);

Serial.print("AUDIO_MIN,");
Serial.println(audioMin);

Serial.print("AUDIO_AVERAGE,");

if(audioSamples > 0)
{
    Serial.println(audioSum / audioSamples);
}
else
{
    Serial.println(0);
}

Serial.println();

sendTimestampEvent("READ_END");
}