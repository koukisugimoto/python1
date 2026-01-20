class Plant:
    def __init__(self, name: str, height: int, day: int) -> None:
        self.name = name
        self.height = height
        self.day = day


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, day: int, color: str) -> None:
        super().__init__(name, height, day)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int, day: int,
                 color: str, prize: int) -> None:
        super().__init__(name, height, day, color)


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


class GardenManager:
    gardens_lst = []

    def __init__(self, owner_name: str) -> None:
        self.plants = []
        self.owner = owner_name
        GardenManager.gardens_lst += [self]

    def add_plant(self, plant):
        self.plants += [plant]

    class GardenStats:
        def get_report(self, plants):
            print(f"=== {self.name}'s Garden Report ===")
            print("Plants in garden:")
            for plant in plants:
                if plant.__class__ == Tree:
                    print(f"- {plant.name}: {plant.height}cm")
                elif plant.__class__ == PrizeFlower:
                    print(f"- {plant.name}: {plant.height}cm, {plant.color}"
                          f"floowers (blooming), Prize point: {plant.prize}")
                elif plant.__class__ == FloweringPlant:
                    print(f"- {plant.name}: {plant.height}cm,"
                          f"{plant.color} floowers (blooming)")
                else:
                    pass
            print()

    @classmethod
    def create_garden_network(cls):
        network = {}
        count = 0
        for garden in cls.gardens_lst:
            network[garden.owner] = garden
            count += 1
        print(f"Total gardens managed: {count}")
        return network

    def grow(self):
        for plant in self.plants:
            plant.height += 1
            print(f"{plant.name} grew 1cm")


if __name__ == "__main__":
    tree = Tree("Oak Tree", 500, 1825, 50)
    flower = FloweringPlant("Rose", 25, 30, "red")
    sunflower = PrizeFlower("Sunflower", 50, 20, "yellow", 10)
    plants = [tree, flower, sunflower]
    garden = GardenManager(plants, "Alice")
    for plant in garden.plants:
        print(f"Added {plant.name} to {garden.name}'s garden")
    print()
    garden.grow(garden)
    print()
    garden.report(garden)
