import random
random.seed(1234)

MINE = 9


def layMines(PMineField: list[list[int]], PMines: int):
    rows = len(PMineField)
    cols = len(PMineField[0]) if rows > 0 else 0
    mines = min(PMines, rows * cols)
    placed = 0
    while placed < mines:
        row = random.randint(0, rows - 1)
        col = random.randint(0, cols - 1)
        if PMineField[row][col] != MINE:
            PMineField[row][col] = MINE
            placed += 1
    return None


def calculateNearbys(PMineField: list[list[int]]) -> None:
    rows = len(PMineField)
    for r in range(rows):
        for c in range(len(PMineField[r])):
            if PMineField[r][c] == MINE:
                continue
            count = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == 0 and dc == 0:
                        continue
                    nr = r + dr
                    nc = c + dc
                    if 0 <= nr < rows and 0 <= nc < len(PMineField[nr]):
                        if PMineField[nr][nc] == MINE:
                            count += 1
            PMineField[r][c] = count
    return None


def generateMinefield(
        PMineField: list[list[int]],
        PRows: int,
        PCols: int,
        PMines: int) -> None:
    PMineField.clear()
    for i in range(PRows):
        PMineField.append([])
        for _ in range(PCols):
            PMineField[i].append(0)
    layMines(PMineField, PMines)
    calculateNearbys(PMineField)
    return None


def showOptions() -> None:
    print("Options:")
    print("1 - Generate minesweeper board")
    print("2 - Show generated board")
    print("3 - Save generated board")
    print("0 - Exit")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def showBoard(PMineField: list[list[int]]) -> None:
    if len(PMineField) == 0:
        print("No board generated yet!")
        return None
    for row in PMineField:
        print(row)
    return None


def saveBoard(PMineField: list[list[int]], PFilename: str) -> None:
    with open(PFilename, "w") as file:
        for row in PMineField:
            file.write(",".join(str(value) for value in row) + "\n")
    return None


def main() -> None:
    mineField: list[list[int]] = []
    print("Program starting.")
    while True:
        showOptions()
        choice = askChoice()
        if choice == 1:
            rows = int(input("Insert rows: "))
            cols = int(input("Insert columns: "))
            mines = int(input("Insert mines: "))
            generateMinefield(mineField, rows, cols, mines)
        elif choice == 2:
            showBoard(mineField)
        elif choice == 3:
            if len(mineField) == 0:
                print("No board generated yet!")
            else:
                filename = input("Insert filename: ")
                saveBoard(mineField, filename)
        elif choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
    mineField.clear()
    print("Program ending.")
    return None

main()