from renderer import HandwritingRenderer
from ocr_engine import OCREngine

from comparison import (
    normalize,
    tokenize,
    calculate_accuracy,
    compare_words,
    calculate_wer,
)

renderer = HandwritingRenderer()

ocr = OCREngine()


def process_handwriting(

    strokes,

    target_text,

    filename,

):

    renderer.render(

        strokes,

        filename,

    )

    recognized_text = ocr.recognize(

        filename

    )

    ocr_text = normalize(

        recognized_text

    )

    ocr_words = tokenize(

        ocr_text

    )

    expected_text = normalize(

        target_text

    )

    expected_words = tokenize(

        expected_text

    )

    correct, total, accuracy = calculate_accuracy(

        expected_words,

        ocr_words,

    )

    missing, extra, wrong = compare_words(

        expected_words,

        ocr_words,

    )

    substitutions, deletions, insertions, wer = calculate_wer(

        expected_words,

        ocr_words,

    )

    return {

        "ocr_text": recognized_text,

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

    }