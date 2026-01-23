class Plant:
    def __init__(self, name: str, height: int, day: int) -> None:
        self.name = name
        self.height = height
        self.day = day

    def grow(self) -> None:
        self.height += 1

    def age(self) -> None:
        self.day += 1


if __name__ == "__main__":
    plant = Plant("Rose", 25, 30)
    for i in range(7):
        if (i == 0):
            print("=== Day 1 ===")
            print(f"{plant.name}: {plant.height}cm, {plant.day} days old")
        elif (i == 6):
            print("=== Day 7 ===")
            print(f"{plant.name}: {plant.height}cm, {plant.day} days old")
            print(f"Growth this week: +{i}cm")
        Plant.grow(plant)
        Plant.age(plant)
