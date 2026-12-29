class Plant:
    def __init__(self, name: str, height: float,
                 age: int, ft_grow: float) -> None:
        self._name = name
        if height < 0:
            print("Error: height can't be negative")
            self._height = 0.0
        else:
            self._height = height
        if age < 0:
            print("Error: age can't be negative")
            self._age = 0
        else:
            self._age = age

        self._ft_grow = ft_grow

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

    def set_height(self, height_2: float) -> None:
        if height_2 < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height_2
            print(f"Height updated: {height_2:.0f}cm")

    def set_age(self, age_2: int) -> None:
        if age_2 < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age_2
            print(f"Age updated: {age_2} days")


if __name__ == "__main__":
    print("=== Garden Security System ===")

    plant = Plant("Rose", 15.0, 10, 0.8)

    print("Plant created: ", end="")
    plant.show()

    plant.set_height(25.0)
    plant.set_age(30)

    plant.set_height(-5.0)
    plant.set_age(-3)

    print("Current state: ", end="")
    plant.show()

    print(
        f"Getter check: height={plant.get_height()}, "
        f"age={plant.get_age()}"
    )

    print("=== Testing invalid initial values ===")
    invalid_plant = Plant("Cactus", -5.0, -2, 0.8)
    invalid_plant.show()
