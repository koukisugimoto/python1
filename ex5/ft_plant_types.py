class Plant:
    def __init__(self, name: str, height: int, day: int) -> None:
        self.name = name
        self.height = height
        self.day = day


class Flower(Plant):
    def __init__(self, name: str, height: int, day: int, color: str) -> None:
        super().__init__(name, height, day)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: int,
                 day: int, trunk_diameter: int) -> None:
        super().__init__(name, height, day, )
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        redius_in_meters = self.height / 100
        area = int(redius_in_meters * redius_in_meters * 3.14)
        print(f"{self.name} provides {area} square meters of shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: int,
                 day: int, harvest_season: str,
                 nutritional_value: str) -> None:
        super().__init__(name, height, day)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


if __name__ == "__main__":
    flower = Flower("Rose", 25, 30, "red")
    tree = Tree("Oak", 500, 1825, 50)
    vegetable = Vegetable("Tomato", 80, 90, "summer", "vitamin C")

    print("=== Garden Plant Types ===")
    print()
    print(f"{flower.name} (Flower): {flower.height}cm, "
          f"{flower.day} days, {flower.color} color")
    flower.bloom()
    print()
    print(f"{tree.name} (Tree): {tree.height}cm, "
          f"{tree.day} days, {tree.trunk_diameter}cm diameter")
    tree.produce_shade()
    print()
    print(f"{vegetable.name} (Vegetable): {vegetable.height}cm, "
          f"{vegetable.day} days, {vegetable.harvest_season} harvest")
    print(f"{vegetable.name} is rich in {vegetable.nutritional_value}")
