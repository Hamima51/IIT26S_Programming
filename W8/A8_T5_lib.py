import hashlib

CREDENTIALS_FILE = "credentials.txt"
DELIMITER = ";"


def hashPassword(PPassword: str) -> str:
    return hashlib.md5(PPassword.encode("utf-8")).hexdigest()


def countUsers() -> int:
    count = 0
    try:
        with open(CREDENTIALS_FILE, "r") as file:
            for line in file:
                if line.strip() != "":
                    count += 1
    except FileNotFoundError:
        return 0
    return count


def registerUser(PUsername: str, PPassword: str) -> None:
    userId = countUsers()
    row = DELIMITER.join([str(userId), PUsername, hashPassword(PPassword)])
    with open(CREDENTIALS_FILE, "a") as file:
        file.write(row + "\n")
    return None


def findUser(PUsername: str, PPassword: str) -> str:
    # Returns the matching credentials row, or "" if login fails
    hashed = hashPassword(PPassword)
    try:
        with open(CREDENTIALS_FILE, "r") as file:
            for line in file:
                row = line.strip()
                if row == "":
                    continue
                columns = row.split(DELIMITER)
                if columns[1] == PUsername and columns[2] == hashed:
                    return row
    except FileNotFoundError:
        return ""
    return ""