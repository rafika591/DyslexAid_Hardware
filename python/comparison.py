import re


def normalize(text):

    text = text.lower()

    text = re.sub(r"[^\w\s]", "", text)

    text = text.strip()

    return text
def tokenize(text):
    
    words = text.split()

    return words
def calculate_accuracy(expected_words, recognized_words):
    
    correct = 0

    minimum = min(len(expected_words), len(recognized_words))

    for i in range(minimum):

        if expected_words[i] == recognized_words[i]:

            correct += 1

    total = len(expected_words)

    if total == 0:

        accuracy = 0

    else:

        accuracy = (correct / total) * 100

    return correct, total, accuracy
def compare_words(expected_words, recognized_words):
    
    missing = []

    extra = []

    wrong = []

    minimum = min(len(expected_words), len(recognized_words))

    # Compare common positions
    for i in range(minimum):

        if expected_words[i] != recognized_words[i]:

            wrong.append(
                (expected_words[i], recognized_words[i])
            )

    # Missing words
    if len(expected_words) > len(recognized_words):

        missing.extend(
            expected_words[minimum:]
        )

    # Extra words
    elif len(recognized_words) > len(expected_words):

        extra.extend(
            recognized_words[minimum:]
        )

    return missing, extra, wrong
def calculate_wer(expected_words, recognized_words):
    
    substitutions = 0
    deletions = 0
    insertions = 0

    minimum = min(len(expected_words), len(recognized_words))

    for i in range(minimum):

        if expected_words[i] != recognized_words[i]:

            substitutions += 1

    if len(expected_words) > len(recognized_words):

        deletions = len(expected_words) - len(recognized_words)

    elif len(recognized_words) > len(expected_words):

        insertions = len(recognized_words) - len(expected_words)

    total = len(expected_words)

    if total == 0:

        wer = 0

    else:

        wer = (substitutions + deletions + insertions) / total

    return (
        substitutions,
        deletions,
        insertions,
        wer,
    )
def calculate_research_wer(expected_words, recognized_words):
    
    rows = len(expected_words) + 1
    cols = len(recognized_words) + 1

    dp = [[0] * cols for _ in range(rows)]

    for i in range(rows):
        dp[i][0] = i

    for j in range(cols):
        dp[0][j] = j

    for i in range(1, rows):

        for j in range(1, cols):

            if expected_words[i - 1] == recognized_words[j - 1]:

                cost = 0

            else:

                cost = 1

            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + cost
            )

    # -----------------------------
    # Backtracking
    # -----------------------------

    i = len(expected_words)
    j = len(recognized_words)

    substitutions = 0
    deletions = 0
    insertions = 0

    while i > 0 or j > 0:

        if (
            i > 0
            and j > 0
            and expected_words[i - 1] == recognized_words[j - 1]
        ):
            i -= 1
            j -= 1

        elif (
            i > 0
            and j > 0
            and dp[i][j] == dp[i - 1][j - 1] + 1
        ):
            substitutions += 1
            i -= 1
            j -= 1

        elif (
            i > 0
            and dp[i][j] == dp[i - 1][j] + 1
        ):
            deletions += 1
            i -= 1

        else:
            insertions += 1
            j -= 1

    total = len(expected_words)

    if total == 0:
        wer = 0
    else:
        wer = (
            substitutions
            + deletions
            + insertions
        ) / total

    return (
        substitutions,
        deletions,
        insertions,
        wer,
    )