import math
from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle, Polygon

# Corner angles in degrees, starting from the top right and moving clockwise
# (in SVG the y-axis points down, so positive angles go clockwise)
CORNER_ANGLES = (-60, 0, 60, 120, 180, 240)


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Draw hexagon")
    print("4 - Save svg")
    print("0 - Exit")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def drawSquare(PDwg: Drawing) -> None:
    print("Insert square")
    left = int(input("- Left edge position: "))
    top = int(input("- Top edge position: "))
    side = int(input("- Side length: "))
    fill = input("- Fill color: ")
    stroke = input("- Stroke color: ")
    PDwg.add(Rect(insert=(left, top), size=(side, side), fill=fill, stroke=stroke))
    return None


def drawCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    centerX = int(input("- Center X position: "))
    centerY = int(input("- Center Y position: "))
    radius = int(input("- Radius: "))
    fill = input("- Fill color: ")
    stroke = input("- Stroke color: ")
    PDwg.add(Circle(center=(centerX, centerY), r=radius, fill=fill, stroke=stroke))
    return None


def calculateHexagonPoints(PCenterX: float, PCenterY: float, PApothem: float) -> list[tuple[int, int]]:
    circumradius = PApothem / math.cos(math.radians(30))
    points: list[tuple[int, int]] = []
    for angle in CORNER_ANGLES:
        x = PCenterX + circumradius * math.cos(math.radians(angle))
        y = PCenterY + circumradius * math.sin(math.radians(angle))
        points.append((round(x), round(y)))
    return points


def drawHexagon(PDwg: Drawing) -> None:
    print("Insert hexagon details:")
    centerX = float(input("Middle point X: "))
    centerY = float(input("Middle point Y: "))
    apothem = float(input("Apothem length: "))
    fill = input("Insert fill: ")
    stroke = input("Insert stroke: ")
    points = calculateHexagonPoints(centerX, centerY, apothem)
    PDwg.add(Polygon(points=points, fill=fill, stroke=stroke))
    points.clear()
    return None


def saveSvg(PDwg: Drawing) -> None:
    filename = input("Insert filename: ")
    print('Saving file to "{}"'.format(filename))
    proceed = input("Proceed (y/n)?: ")
    if proceed.lower() == "y":
        PDwg.saveas(filename, pretty=True, indent=2)
        print("Vector saved successfully!")
    else:
        print("Saving cancelled.")
    return None


def main() -> None:
    print("Program starting.")
    dwg = Drawing()
    while True:
        showOptions()
        choice = askChoice()
        if choice == 1:
            drawSquare(dwg)
        elif choice == 2:
            drawCircle(dwg)
        elif choice == 3:
            drawHexagon(dwg)
        elif choice == 4:
            saveSvg(dwg)
        elif choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
    print("Program ending.")
    return None

main()