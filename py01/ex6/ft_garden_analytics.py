class Plant:

    class Stats:

        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def increment_grow(self) -> None:
            self._grow_count += 1

        def increment_age(self) -> None:
            self._age_count += 1

        def increment_show(self) -> None:
            self._show_count += 1

        def show_stats(self) -> None:
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, {self._show_count} show")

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
        self._stats = Plant.Stats()

    @staticmethod
    def is_older_year(age: int) -> bool:
        return age > 365

    @classmethod
    def creat_unknown(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)

    def grow(self) -> None:
        self._height += self._ft_grow
        self._stats.increment_grow()

    def age(self) -> None:
        self._age += 1
        self._stats.increment_age()

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")
        self._stats.increment_show()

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

    def show_stats(self) -> None:
        self._stats.show_stats()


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
        self._shade_count = 0

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and "
            f"{self._trunk_diameter:.1f}cm wide."
        )
        self._shade_count += 1

    def show_stats(self) -> None:
        super().show_stats()
        print(f"Shade: {self._shade_count}")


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


class Seed(Flower):

    def __init__(self, name: str, height: float, age: int,
                 ft_grow: float, color: str) -> None:
        super().__init__(name, height, age, ft_grow, color)
        self._seed_count = 0

    def bloom(self) -> None:
        super().bloom()
        self._seed_count = 42

    def show(self) -> None:
        super().show()
        print(f"{self._seed_count}")


def display_statistics(plant: Plant) -> None:
    plant.show_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("\n=== Check year-old ===")
    for days in (30, 400, 365, 366, 0, -10):
        print(f"Is {days} days more than a year? "
              f"-> {Plant.is_older_year(days)}")

    print("\n=== Flower ===")
    rose = Flower("Rose", 15.0, 10, 8.0, "red")
    rose.show()
    display_statistics(rose)

    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_statistics(rose)

    print("\n=== Tree ===")
    oak = Tree("Oak", 200.0, 365, 2.0, 5.0)
    oak.show()
    display_statistics(oak)

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_statistics(oak)

    print("\n=== Seed ===")
    sunflower = Seed("Sunflower", 80.0, 45, 30.0, "yellow")
    sunflower.show()

    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    for _ in range(20):
        sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_statistics(sunflower)

    print("\n=== Anonymous ===")
    unknown = Plant.creat_unknown()
    unknown.show()
    display_statistics(unknown)

    print("\n=== Vegetable ===")
    tomato = Vegetable("Tomato", 5.0, 10, 2.1, "April")
    tomato.show()

    for _ in range(20):
        tomato.grow()
        tomato.age()

    tomato.show()
    display_statistics(tomato)

    print("\n=== Independent statistics ===")
    rose2 = Flower("Rose 2", 10.0, 5, 1.0, "white")
    display_statistics(rose2)
    display_statistics(rose)

    print("\n=== Repeated shade ===")
    oak.produce_shade()
    oak.produce_shade()
    display_statistics(oak)

    print("\n=== Repeated bloom ===")
    sunflower.bloom()
    sunflower.bloom()
    sunflower.show()
    display_statistics(sunflower)

    print("\n=== Invalid values ===")
    invalid = Plant("Invalid", -10.0, -5, 1.0)
    invalid.show()
    invalid.set_height(-20.0)
    invalid.set_age(-10)
    invalid.show()
    display_statistics(invalid)
