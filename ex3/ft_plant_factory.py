class Plant:
    def __init__(self, name: str, height: int, day: int) -> None:
        self.name = name
        self.height = height
        self.day = day


if __name__ == "__main__":
    plant_data_list = [
        ("Rose", 25, 30),
        ("Oak", 200, 365),
        ("Cactus", 5, 90),
        ("Sunflower", 80, 45),
        ("Fern", 15, 120),
    ]
    print("=== Plant Factory Output ===")
    count = 0
    for plant_data in plant_data_list:
        plant = Plant(plant_data[0], plant_data[1], plant_data[2])
        print(f"Created: {plant.name} ({plant.height}cm, {plant.day} days)")
        count += 1
    print()
    print(f"Total plants created: {count}")
