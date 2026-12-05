import os

PROGRESS_FILE = "player_progress.txt"
HEADER = "current_location;next_location;passphrase"
INITIAL_ROW = "0;1;qvfpvcyvar"
DELIMITER = ";"
LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PLACES = [
    "home",
    "Galba's palace",
    "Otho's palace",
    "Vitellius' palace",
    "Vespasian's palace",
]


def rot13(PText: str) -> str:
    result = ""
    for char in PText:
        if char in LOWER_ALPHABETS:
            result += LOWER_ALPHABETS[(LOWER_ALPHABETS.index(char) + 13) % 26]
        elif char in UPPER_ALPHABETS:
            result += UPPER_ALPHABETS[(UPPER_ALPHABETS.index(char) + 13) % 26]
        else:
            result += char
    return result


def initProgress() -> None:
    if not os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "w") as file:
            file.write(HEADER + "\n")
            file.write(INITIAL_ROW + "\n")
    return None


def readLastRow() -> str:
    lastRow = ""
    with open(PROGRESS_FILE, "r") as file:
        for line in file:
            if line.strip() != "":
                lastRow = line.strip()
    return lastRow


def main() -> None:
    print("Travel starting.")
    initProgress()

    parts = readLastRow().split(DELIMITER)
    currentId = int(parts[0])
    nextId = int(parts[1])
    cipheredPass = parts[2]
    plainPass = rot13(cipheredPass)

    if nextId >= len(PLACES):
        print("All Emperors' messages have been collected.")
        print("Travel ending.")
        return None

    if currentId == 0:
        print("Currently at home.")
    else:
        print("Currently at {}.".format(PLACES[currentId]))
    print("Travelling to {}...".format(PLACES[nextId]))
    print("...Arriving to the {}.".format(PLACES[nextId]))
    print("Passing the guard at the entrance.")
    print('"{}!"'.format(plainPass.capitalize()))

    print("Looking for the message in the palace...")
    with open("{}_{}.gkg".format(nextId, cipheredPass), "r") as file:
        cipheredMessage = file.read()
    print("Ah, there it is! Seems cryptic.")

    firstLine = cipheredMessage.split("\n")[0].strip()
    with open(PROGRESS_FILE, "a") as file:
        file.write(firstLine + "\n")
    print("[Game] Progress autosaved!")

    print("Deciphering Emperor's message...")
    with open("{}-{}.txt".format(nextId, plainPass), "w") as file:
        file.write(rot13(cipheredMessage))
    print("Looks like I've got now the plain version copy of the Emperor's message.")
    print("Time to leave...")
    print("Travel ending.")
    return None

main()