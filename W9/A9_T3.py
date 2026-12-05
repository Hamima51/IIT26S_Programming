import sys


def main() -> None:
    print("Program starting.")
    filename = input("Insert filename: ")
    try:
        with open(filename, "r") as file:
            content = file.read()
    except FileNotFoundError:
        print('Error! File "{}" doesn\'t exist.'.format(filename))
        sys.exit(1)
    print("## {} ##".format(filename))
    print(content, end="")
    if not content.endswith("\n"):
        print()
    print("## {} ##".format(filename))
    print("Program ending.")
    return None

main()