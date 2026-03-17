def check_temperature(temp_str: str) -> None:
    print(f"Testing temperature: {temp_str}")

    try:
        temperature = int(temp_str)
    except ValueError:
        raise ValueError(
            f"Error: '{temp_str}' is not a valid number\n"
        )

    if temperature < 0:
        raise ValueError(
            f"Error: {temperature}°C is too cold for plants (min 0°C)\n"
        )

    if temperature > 40:
        raise ValueError(
            f"Error: {temperature}°C is too hot for plants (max 40°C)\n"
        )

    print(f"Temperature {temperature}°C is perfect for plants!\n")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")

    try:
        check_temperature("25")
    except ValueError as error:
        print(error)

    try:
        check_temperature("abc")
    except ValueError as error:
        print(error)

    try:
        check_temperature("100")
    except ValueError as error:
        print(error)

    try:
        check_temperature("-50")
    except ValueError as error:
        print(error)

    print("All tests completed - program didn't crash!")
