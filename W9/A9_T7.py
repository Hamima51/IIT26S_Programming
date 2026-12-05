import sys
import os


def showHelp() -> None:
    print("Invalid amount of arguments.")
    print("Usage: python A9_T7.py <source_file> <destination_file>")
    return None


def copyFile(PSrcFile: str, PDstFile: str) -> None:
    proceed = True
    if os.path.exists(PDstFile):
        answer = input('Destination file "{}" exists. Overwrite (y/n)?: '.format(PDstFile))
        proceed = answer.lower() == "y"
    if proceed:
        try:
            print('Copying file "{}" to "{}".'.format(PSrcFile, PDstFile))
            with open(PSrcFile, "r") as source:
                content = source.read()
            with open(PDstFile, "w") as destination:
                destination.write(content)
        except OSError as error:
            print("Error! Copying failed: {}".format(error))
            sys.exit(-1)
    else:
        print("Copying cancelled.")
    return None


def main() -> None:
    print("Program starting.")
    if len(sys.argv) == 3:
        srcFile = sys.argv[1]
        dstFile = sys.argv[2]
        print('Source file "{}"'.format(srcFile))
        print('Destination file "{}"'.format(dstFile))
        copyFile(srcFile, dstFile)
    else:
        showHelp()
    print("Program ending.")
    return None

main()