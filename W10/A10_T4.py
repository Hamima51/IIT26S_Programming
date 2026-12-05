import sys


def merge(PLeft: list[int], PRight: list[int], PMerge: list[int], PAsc: bool = True) -> None:
    PMerge.clear()
    i = 0
    j = 0
    while i < len(PLeft) and j < len(PRight):
        if (PAsc and PLeft[i] <= PRight[j]) or (not PAsc and PLeft[i] >= PRight[j]):
            PMerge.append(PLeft[i])
            i += 1
        else:
            PMerge.append(PRight[j])
            j += 1
    while i < len(PLeft):
        PMerge.append(PLeft[i])
        i += 1
    while j < len(PRight):
        PMerge.append(PRight[j])
        j += 1
    return None


def mergeSort(PValues: list[int], PAsc: bool = True) -> None:
    if len(PValues) <= 1:
        return None
    mid = len(PValues) // 2
    left = PValues[:mid]
    right = PValues[mid:]
    mergeSort(left, PAsc)
    mergeSort(right, PAsc)
    merged: list[int] = []
    merge(left, right, merged, PAsc)
    for i in range(len(merged)):
        PValues[i] = merged[i]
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
    mergeSort(ascending)
    displayValues("Ascending", filename, ascending)

    descending = values[:]
    mergeSort(descending, False)
    displayValues("Descending", filename, descending)

    values.clear()
    ascending.clear()
    descending.clear()
    print("Program ending.")
    return None

main()