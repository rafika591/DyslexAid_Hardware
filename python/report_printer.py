def print_speech_report(result):
    
    print()
    print("RECOGNIZED TEXT:")
    print(result["speech_text"])
    print()

    print("EXPECTED WORDS")
    print(result["expected_words"])
    print()

    print("RECOGNIZED WORDS")
    print(result["recognized_words"])
    print()

    print("--------------------------------")
    print("ASSESSMENT REPORT")
    print("--------------------------------")
    print("Correct Words :", result["correct"])
    print("Total Words   :", result["total"])
    print(f"Accuracy      : {result['accuracy']:.2f}%")
    print("--------------------------------")
    print()

    print("========== WORD ANALYSIS ==========")
    print()

    print("Missing Words:")

    if not result["missing"]:
        print("None")
    else:
        for word in result["missing"]:
            print("-", word)

    print()

    print("Extra Words:")

    if not result["extra"]:
        print("None")
    else:
        for word in result["extra"]:
            print("-", word)

    print()

    print("Wrong Words:")

    if not result["wrong"]:
        print("None")
    else:
        for expected, recognized in result["wrong"]:
            print(expected, "->", recognized)

    print()

    print("===================================")
    print()

    print("========== BASIC WER ==========")
    print()

    print("Substitutions :", result["substitutions"])
    print("Deletions     :", result["deletions"])
    print("Insertions    :", result["insertions"])
    print(f"WER           : {result['wer']:.3f}")

    print()

    print("===============================")
    print()

    print("======= RESEARCH WER =======")
    print()

    print("Substitutions :", result["research_substitutions"])
    print("Deletions     :", result["research_deletions"])
    print("Insertions    :", result["research_insertions"])
    print(f"WER           : {result['research_wer']:.3f}")

    print()

    print("============================")
    print()
    
def print_handwriting_report(result):
    
    print()
    print("========== HANDWRITING REPORT ==========")
    print()

    print("OCR TEXT")
    print(result["ocr_text"])
    print()

    print("Correct Words :", result["correct"])
    print("Total Words   :", result["total"])
    print(f"Accuracy      : {result['accuracy']:.2f}%")

    print()

    print("Missing Words :")

    if not result["missing"]:
        print("None")
    else:
        for word in result["missing"]:
            print("-", word)

    print()

    print("Extra Words :")

    if not result["extra"]:
        print("None")
    else:
        for word in result["extra"]:
            print("-", word)

    print()

    print("Wrong Words :")

    if not result["wrong"]:
        print("None")
    else:
        for expected, recognized in result["wrong"]:
            print(expected, "->", recognized)

    print()

    print("Substitutions :", result["substitutions"])
    print("Deletions     :", result["deletions"])
    print("Insertions    :", result["insertions"])
    print(f"WER           : {result['wer']:.3f}")

    print()

    print("========================================")
    print()