def askDimension(PPrompt: str) -> float:
    Feed = input("Insert {}: ".format(PPrompt))
    return float(Feed)


def calcRectangleArea(PWidth: float, PHeight: float) -> float:
    Area = PWidth * PHeight
    return Area


def main() -> None:
    print("Program starting.")
    width = askDimension("width")
    height = askDimension("height")
    area = calcRectangleArea(width, height)
    print("Area is {}²".format(area))
    print("Program ending.")
    return None

main()