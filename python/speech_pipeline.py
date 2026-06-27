from speech_to_text import recognize

from comparison import (
    normalize,
    tokenize,
    calculate_accuracy,
    compare_words,
    calculate_wer,
    calculate_research_wer,
)


def process_speech(
    audio_path,
    target_text,
):

    # ----------------------------
    # Speech Recognition
    # ----------------------------

    text = recognize(audio_path)

    text = normalize(text)

    recognized_words = tokenize(text)

    # ----------------------------
    # Expected Sentence
    # ----------------------------

    expected_text = normalize(target_text)

    expected_words = tokenize(expected_text)

    # ----------------------------
    # Accuracy
    # ----------------------------

    correct, total, accuracy = calculate_accuracy(

        expected_words,

        recognized_words,

    )

    # ----------------------------
    # Word Analysis
    # ----------------------------

    missing, extra, wrong = compare_words(

        expected_words,

        recognized_words,

    )

    # ----------------------------
    # Basic WER
    # ----------------------------

    substitutions, deletions, insertions, wer = calculate_wer(

        expected_words,

        recognized_words,

    )

    # ----------------------------
    # Research WER
    # ----------------------------

    s, d, i, research_wer = calculate_research_wer(

        expected_words,

        recognized_words,

    )

    # ----------------------------
    # Return Everything
    # ----------------------------

    return {

        "speech_text": text,

        "recognized_words": recognized_words,

        "expected_words": expected_words,

        "correct": correct,

        "total": total,

        "accuracy": accuracy,

        "missing": missing,

        "extra": extra,

        "wrong": wrong,

        "substitutions": substitutions,

        "deletions": deletions,

        "insertions": insertions,

        "wer": wer,

        "research_substitutions": s,

        "research_deletions": d,

        "research_insertions": i,

        "research_wer": research_wer,

    }