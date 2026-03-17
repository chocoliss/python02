class GardenError(Exception):
    pass


class WaterLevelError(GardenError):
    pass


class SunlightError(GardenError):
    pass


class GardenManager:
    def __init__(self: "GardenManager") -> None:
        self.plants = []

    def add_plant(
        self: "GardenManager",
        plant_name: str,
        water_plant: int,
        plant_health: int
    ) -> None:
        if plant_name == "":
            try:
                raise ValueError("Plant name cannot be empty!")
            except ValueError as error:
                print(f"Error adding plant: {error}")
            return

        print(f"Added {plant_name} successfully")
        self.plants.append(
            {
                "name": plant_name,
                "water": water_plant,
                "sun": plant_health,
            }
        )

    def watering_plants(self: "GardenManager") -> None:
        print("Opening watering system")
        try:
            for plant in self.plants:
                print(f"Watering {plant['name']} - success")
        except GardenError as error:
            print(f"Error: {error}")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self: "GardenManager") -> None:
        for plant in self.plants:
            name = plant["name"]
            water = plant["water"]
            health = plant["sun"]

            try:
                if water < 1:
                    raise ValueError(
                        f"Water level {water} is too low (min 1)"
                    )
                if water > 10:
                    raise ValueError(
                        f"Water level {water} is too high (max 10)"
                    )
            except ValueError as error:
                print(f"Error: checking {name}: {error}")
                return

            try:
                if health < 2:
                    raise ValueError(
                        f"Sunlight hours {health} is too low (min 2)"
                    )
                if health > 12:
                    raise ValueError(
                        f"Sunlight hours {health} is too high (max 12)"
                    )
            except ValueError as error:
                print(f"Error: checking {name}: {error}")
                return

            print(f"{name} : healthy (water: {water}, sun: {health})")


def test_garden_management() -> None:
    print("=== Garden Management System ===\n")
    garden = GardenManager()

    print("Adding plants to garden...")
    garden.add_plant("tomato", water_plant=5, plant_health=8)
    garden.add_plant("lettuce", water_plant=15, plant_health=6)
    garden.add_plant("", water_plant=3, plant_health=5)

    print("\nWatering plants...")
    garden.watering_plants()

    print("\nChecking plant health...")
    garden.check_plant_health()

    print("\nTesting error recovery...")
    try:
        raise GardenError("Not enough water in tank")
    except GardenError as error:
        print(f"Caught GardenError: {error}")
        print("System recovered and continuing...")

    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
