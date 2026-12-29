class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


obj1 = Plant("Rose", 25, 30)
obj2 = Plant("Sunflower", 80, 45)
obj3 = Plant("Cactus", 15, 120)

if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    obj1.show()
    obj2.show()
    obj3.show()
