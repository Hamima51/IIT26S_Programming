DELIMITER = ","


def collectWords() -> str:
    words = ""
    while True:
        word = input("Insert word(empty stops): ")
        if word == "":
            break
        if words == "":
            words = word
        else:
            words += DELIMITER + word
    return words


def analyseWords(PWords: str) -> None:
    if PWords == "":
        wordList = []
    else:
        wordList = PWords.split(DELIMITER)
    wordCount = len(wordList)
    charCount = sum(len(w) for w in wordList)
    avg = charCount / wordCount if wordCount > 0 else 0
    print("- {} Words".format(wordCount))
    print("- {} Characters".format(charCount))
    print("- {:.2f} Average word length".format(avg))
    return None


def main() -> None:
    print("Program starting.")
    words = collectWords()
    analyseWords(words)
    print("Program ending.")
    return None

main()