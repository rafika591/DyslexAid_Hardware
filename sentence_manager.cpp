#include "sentence_manager.h"
#include "sentences.h"

static uint8_t currentIndex = 0;

//---------------------------------------

void sentenceInit()
{
    currentIndex = 0;
}

//---------------------------------------

String getCurrentSentence()
{
    return sentenceList[currentIndex];
}

//---------------------------------------

uint8_t getCurrentSentenceID()
{
    return currentIndex + 1;
}

//---------------------------------------

bool nextSentence()
{
    currentIndex++;

    if(currentIndex >= TOTAL_SENTENCES)
    {
        return false;
    }

    return true;
}

//---------------------------------------

uint8_t totalSentences()
{
    return TOTAL_SENTENCES;
}