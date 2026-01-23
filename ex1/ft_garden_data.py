class Plant:
    def __init__(self, name: str, height: int, day: int) -> None:
        self.name = name
        self.height = height
        self.day = day


if __name__ == "__main__":
    plant1 = Plant("Rose", 25, 30)
    plant2 = Plant("Sunflower", 80, 45)
    plant3 = Plant("Cactus", 15, 120)
    plants = [plant1, plant2, plant3]
    print("=== Garden Plant Registry ===")
    for i in range(3):
        plant = plants[i]
        print(f"{plant.name}: {plant.height}cm, {plant.day} days old")
