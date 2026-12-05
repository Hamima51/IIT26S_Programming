import copy
import time
from typing import Callable


def showOptions() -> None:
    print("Options:")
    print("1 - Read dataset values")
    print("2 - Measure speeds")
    print("3 - Save results")
    print("0 - Exit")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def readValues(PFilename: str, PValues: list[int]) -> None:
    PValues.clear()
    with open(PFilename, "r") as file:
        for line in file:
            row = line.strip()
            if row == "":
                continue
            PValues.append(int(row))
    return None


def quickSort(PNums: list[int]) -> list[int]:
    if len(PNums) <= 1:
        return PNums
    pivot = PNums[len(PNums) // 2]
    lower = [n for n in PNums if n < pivot]
    equal = [n for n in PNums if n == pivot]
    higher = [n for n in PNums if n > pivot]
    return quickSort(lower) + equal + quickSort(higher)


def bubbleSort(PNums: list[int]) -> list[int]:
    length = len(PNums)
    for iteration in range(length - 1):
        for current in range(length - iteration - 1):
            if PNums[current] > PNums[current + 1]:
                temp = PNums[current]
                PNums[current] = PNums[current + 1]
                PNums[current + 1] = temp
    return PNums


def measureSortingTime(PSortingAlgorithm: Callable, PArr: list[int]) -> int:
    startTime = time.perf_counter_ns()
    PSortingAlgorithm(PArr)
    endTime = time.perf_counter_ns()
    return endTime - startTime


def measureSpeeds(PFilename: str, PValues: list[int], PResults: list[str]) -> None:
    PResults.clear()
    builtinTime = measureSortingTime(sorted, copy.deepcopy(PValues))
    bubbleTime = measureSortingTime(bubbleSort, copy.deepcopy(PValues))
    quickTime = measureSortingTime(quickSort, copy.deepcopy(PValues))
    PResults.append("Measured speeds for dataset '{}':".format(PFilename))
    PResults.append("- Built-in sorted {} ns".format(builtinTime))
    PResults.append("- Buble sort {} ns".format(bubbleTime))
    PResults.append("- Quick sort {} ns".format(quickTime))
    return None


def saveResults(PFilename: str, PResults: list[str]) -> None:
    with open(PFilename, "w") as file:
        for row in PResults:
            file.write(row + "\n")
    return None


def main() -> None:
    values: list[int] = []
    results: list[str] = []
    datasetName = ""
    print("Program starting.")
    while True:
        showOptions()
        choice = askChoice()
        if choice == 1:
            datasetName = input("Insert dataset filename: ")
            readValues(datasetName, values)
        elif choice == 2:
            if len(values) == 0:
                print("Read dataset values first!")
            else:
                measureSpeeds(datasetName, values, results)
                for row in results:
                    print(row)
        elif choice == 3:
            if len(results) == 0:
                print("Measure speeds first!")
            else:
                filename = input("Insert results filename: ")
                saveResults(filename, results)
        elif choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
    values.clear()
    results.clear()
    print("Program ending.")
    return None

main()