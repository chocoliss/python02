def garden_operations(error: Exception) -> None:
    if isinstance(error, ValueError):
        print("Caught ValueError: invalid literal for int()\n")
    elif isinstance(error, ZeroDivisionError):
        print("Caught ZeroDivisionError: division by zero\n")
    elif isinstance(error, FileNotFoundError):
        print(
            "Caught FileNotFoundError: "
            "No such file 'missing.txt'\n"
        )
    elif isinstance(error, KeyError):
        print("Caught KeyError: 'missing_plant'\n")


def test_error_types(
    testnb: str,
    divisor: int,
    filename: str,
    key: str
) -> None:
    print("=== Garden Error Types Demo ===\n")
    plant = {
        "oak": "tree",
        "sunflower": "flower",
    }

    print("Testing ValueError...")
    try:
        int(testnb)
    except ValueError as error:
        garden_operations(error)

    print("Testing ZeroDivisionError...")
    try:
        10 / divisor
    except ZeroDivisionError as error:
        garden_operations(error)

    print("Testing FileNotFoundError...")
    try:
        with open(filename):
            pass
    except FileNotFoundError as error:
        garden_operations(error)

    print("Testing KeyError...")
    try:
        plant[key]
    except KeyError as error:
        garden_operations(error)

    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types("abc", 0, "file.txt", "rose")
