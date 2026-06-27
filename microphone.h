#ifndef MICROPHONE_MANAGER_H
#define MICROPHONE_MANAGER_H

#include <Arduino.h>

void microphoneInit();

int getAudioLevel();

void processReading();

#endif