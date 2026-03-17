def water_plants(plant_list: list) -> None:
    try:
        print("Opening watering system")
        for plant in plant_list:
            if plant is None:
                raise ValueError(
                    "Cannot water None - invalid plant!"
                )
            print(f"Watering {plant}")
    except ValueError as error:
        print(f"Error: {error}")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")

    print("Testing normal watering...")
    plants = ["tomato", "lettuce", "carrots"]
    water_plants(plants)
    print("Watering completed successfully!\n")

    print("Testing with error...")
    plants = ["tomato", None, "potato"]
    water_plants(plants)

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
