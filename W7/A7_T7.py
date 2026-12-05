ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SEPARATOR = ":"


def readConfig(PFilename: str, PRotors: list[str]) -> str:
    PRotors.clear()
    reflector = ""
    with open(PFilename, "r") as file:
        for line in file:
            row = line.strip()
            if row == "":
                continue
            name, value = row.split(SEPARATOR)
            if name.startswith("Rotor"):
                PRotors.append(value)
            elif name == "Reflector":
                reflector = value
    return reflector


def rotate(PPositions: list[int]) -> None:
    PPositions[0] = (PPositions[0] + 1) % 26
    if PPositions[0] == 0:
        PPositions[1] = (PPositions[1] + 1) % 26
        if PPositions[1] == 0:
            PPositions[2] = (PPositions[2] + 1) % 26
    return None


def scramble(PLetter: str, PRotors: list[str], PPositions: list[int], PReflector: str) -> str:
    index = ALPHABETS.index(PLetter)
    # Forward pass-through, rotors 1-3
    for i in range(3):
        shifted = (index + PPositions[i]) % 26
        index = (PRotors[i].index(ALPHABETS[shifted]) - PPositions[i]) % 26
    # Reflector
    index = ALPHABETS.index(PReflector[index])
    # Reverse pass-through, rotors 3-1
    for i in range(2, -1, -1):
        shifted = (index + PPositions[i]) % 26
        letter = PRotors[i][shifted]
        index = (ALPHABETS.index(letter) - PPositions[i]) % 26
    return ALPHABETS[index]


def convertRow(PRow: str, PRotors: list[str], PReflector: str) -> str:
    positions: list[int] = [0, 0, 0]
    result = ""
    for char in PRow.upper():
        if char in ALPHABETS:
            rotate(positions)
            converted = scramble(char, PRotors, positions, PReflector)
            print('Character "{}" illuminated as "{}"'.format(char, converted))
            result += converted
        else:
            result += char
    positions.clear()
    return result


def main() -> None:
    rotors: list[str] = []
    filename = input("Insert config(filename): ")
    reflector = readConfig(filename, rotors)
    plugs = input("Insert plugs (y/n)?: ")
    if plugs.lower() == "y":
        print("Plugboard is not implemented. No extra plugs inserted.")
    else:
        print("No extra plugs inserted.")
    print("Enigma initialized.")
    while True:
        row = input("Insert row (empty stops): ")
        if row == "":
            break
        print('Converted row - "{}".'.format(convertRow(row, rotors, reflector)))
    rotors.clear()
    print("Enigma closing.")
    return None

main()