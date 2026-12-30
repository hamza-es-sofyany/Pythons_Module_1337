class Plant:
    def __init__(self, name: str, height: float,
                 age: int) -> None:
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
