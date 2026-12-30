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

    def grow(self) -> None:
        self._height += self._ft_grow

    def age(self) -> None:
        self._age += 1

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


class Flower(Plant):

    def __init__(self, name: str, height: float, age: int,
                 ft_grow: float, color: str) -> None:
        super().__init__(name, height, age, ft_grow)
        self._color = color
        self._has_bloomed = False

    def bloom(self) -> None:
        self._has_bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._has_bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):

    def __init__(self, name: str, height: float, age: int,
                 ft_grow: float, trunk_diameter: float) -> None:
        super().__init__(name, height, age, ft_grow)
        self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and "
            f"{self._trunk_diameter:.1f}cm wide."
        )


class Vegetable(Plant):

    def __init__(self, name: str, height: float, age: int,
                 ft_grow: float, harvest_season: str) -> None:
        super().__init__(name, height, age, ft_grow)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 1

    def age(self) -> None:
        super().age()


flow = Flower("Rose", 15.0, 10, 0.5, "red")
tre = Tree("Oak", 200, 365, 1, 5)
veget = Vegetable("Tomato", 5, 10, 2.1, "April")

if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    flow.show()
    print("[asking the rose to bloom]")
    flow.bloom()
    flow.show()

    print("=== Tree")
    tre.show()
    print("[asking the oak to produce shade]")
    tre.produce_shade()

    print("=== Vegetable")
    veget.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        veget.grow()
        veget.age()
    veget.show()
