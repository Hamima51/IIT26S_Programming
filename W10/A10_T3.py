import sys


def bubbleSort(PValues: list[int], PAsc: bool = True) -> None:
    length = len(PValues)
    for iteration in range(length - 1):
        for current in range(length - iteration - 1):
            nxt = current + 1
            if (PAsc and PValues[current] > PValues[nxt]) or \
               (not PAsc and PValues[current] < PValues[nxt]):
                temp = PValues[current]
                PValues[current] = PValues[nxt]
                PValues[nxt] = temp
    return None


def readValues(PFilename: str, PValues: list[int]) -> None:
    PValues.clear()
    with open(PFilename, "r") as file:
        for line in file:
            row = line.strip()
            if row == "":
                continue
            PValues.append(int(row))
    return None


def displayValues(PTitle: str, PFilename: str, PValues: list[int]) -> None:
    print("{} '{}' -> {}".format(PTitle, PFilename, ", ".join(str(v) for v in PValues)))
    return None


def main() -> None:
    values: list[int] = []
    print("Program starting.")
    if len(sys.argv) == 2:
        filename = sys.argv[1]
    else:
        filename = input("Insert filename: ")
    readValues(filename, values)
    displayValues("Raw", filename, values)

    ascending = values[:]
    bubbleSort(ascending)
    displayValues("Ascending", filename, ascending)

    descending = values[:]
    bubbleSort(descending, False)
    displayValues("Descending", filename, descending)

    values.clear()
    ascending.clear()
    descending.clear()
    print("Program ending.")
    return None

main()