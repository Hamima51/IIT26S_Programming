import sys


def main() -> None:
    print("Program starting.")
    code = int(input("Insert exit code(0-255): "))
    if code == 0:
        print("Clean exit")
    else:
        print("Exit with error code {}".format(code))
    sys.exit(code)
    return None

main()