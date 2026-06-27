#ifndef SENTENCE_MANAGER_H
#define SENTENCE_MANAGER_H

#include <Arduino.h>

void sentenceInit();

String getCurrentSentence();

uint8_t getCurrentSentenceID();

bool nextSentence();

uint8_t totalSentences();

#endif