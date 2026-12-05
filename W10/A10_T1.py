def readValues(PFilename: str, PValues: list[int]) -> None:
    PValues.clear()
    with open(PFilename, "r") as file:
        for line in file:
            row = line.strip()
            if row == "":
                continue
            PValues.append(int(row))
    return None


def displayVertically(PValues: list[int]) -> None:
    print("# --- Vertically --- #")
    for value in PValues:
        print(value)
    print("# --- Vertically --- #")
    return None


def displayHorizontally(PValues: list[int]) -> None:
    print("# --- Horizontally --- #")
    print(", ".join(str(value) for value in PValues))
    print("# --- Horizontally --- #")
    return None


def main() -> None:
    values: list[int] = []
    print("Program starting.")
    filename = input("Insert filename: ")
    readValues(filename, values)
    displayVertically(values)
    displayHorizontally(values)
    values.clear()
    print("Program ending.")
    return None

main()