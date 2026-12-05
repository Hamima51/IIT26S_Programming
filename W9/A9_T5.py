BYTE_MIN = 0
BYTE_MAX = 255


def askByte(PPrompt: str) -> int:
    value = int(input(PPrompt))  # raises ValueError for text and non-integers
    if value < BYTE_MIN or value > BYTE_MAX:
        raise ValueError("Value out of range.")
    return value


def main() -> None:
    print("Program starting.")
    try:
        red = askByte("Insert red: ")
        green = askByte("Insert green: ")
        blue = askByte("Insert blue: ")
        print("RGB Details:")
        print("- Red {}".format(red))
        print("- Green {}".format(green))
        print("- Blue {}".format(blue))
        print("- Hex #{:02x}{:02x}{:02x}".format(red, green, blue))
    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")
    print("Program ending.")
    return None

main()