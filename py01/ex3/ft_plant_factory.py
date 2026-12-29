class Plant:
    def __init__(self, name: str, height: float,
                 age: int, ft_grow: float) -> None:
        self.name = name
        self.height = height
        self.age_in = age
        self.ft_grow = ft_grow

    def show(self) -> None:
        print(
            f"Created: {self.name}: "
            f"{self.height:.1f}cm, {self.age_in} days old")

    def grow(self) -> None:
        self.height += self.ft_grow

    def age(self) -> None:
        self.age_in += 1


obj1 = Plant("Rose", 25.0, 30, 0.8)
obj2 = Plant("Cactus", 5.0, 90, 0.8)
obj3 = Plant("Oak", 200, 365, 0.8)
obj4 = Plant("Sunflower", 80.0, 45, 0.8)
obj5 = Plant("Fern", 15.0, 120, 0.8)

if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    obj1.show()
    obj2.show()
    obj3.show()
    obj4.show()
    obj5.show()
