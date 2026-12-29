class Plant:
    def __init__(self, name: str, height: float,
                 age: int, ft_grow: float) -> None:
        self.name = name
        self.height = height
        self.age_in = age
        self.ft_grow = ft_grow

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_in} days old")

    def grow(self) -> None:
        self.height += self.ft_grow

    def age(self) -> None:
        self.age_in += 1


obj1 = Plant("Rose", 25.0, 30, 0.8)

if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    obj1.show()
    before_height = obj1.height
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        obj1.age()
        obj1.grow()
        obj1.show()
    total = obj1.height - before_height
    print(f"Growth this week: {total:.1f}cm")
