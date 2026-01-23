class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color


class PrizeFlower(FloweringPlant):
    def __init__(self, name: str, height: int, age: int,
                 color: str, prize: int) -> None:
        super().__init__(name, height, age, color)
        self.prize = prize


class Tree(Plant):
    def __init__(self, name: str, height: int,
                 age: int, trunk_diameter: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter


class GardenManager:
    gardens_lst = []

    def __init__(self, owner_name: str) -> None:
        self.plants = []
        self.owner = owner_name
        self.stats = self.GardenStats()
        GardenManager.gardens_lst += [self]

    @staticmethod
    def validate_height(height) -> None:
        return 0 <= height

    @classmethod
    def create_garden_network(cls) -> dict:
        network = {}
        count = 0

        scores_str = ""
        first = True

        for garden in cls.gardens_lst:
            network[garden.owner] = garden
            count += 1
            score = garden.stats.calculate_score(garden.plants)

            if first:
                scores_str += f"{garden.owner}: {score}"
                first = False
            else:
                scores_str += f", {garden.owner}: {score}"

        print(f"Height validation test: {cls.validate_height(10)}")
        print(f"Garden scores - {scores_str}")
        print(f"Total gardens managed: {count}")
        return network

    def add_plant(self, plant) -> None:
        self.plants += [plant]
        print(f"Added {plant.name} to {self.owner}'s garden")

    def grow(self) -> None:
        print(f"{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.height += 1
            print(f"{plant.name} grew 1cm")

    class GardenStats:
        def calculate_score(self, plants) -> None:
            score = 0
            for plant in plants:
                score += plant.height
                if plant.__class__.__name__ == "PrizeFlower":
                    score += plant.prize
            return score

        def get_report(self, plants, owner_name) -> None:
            print(f"=== {owner_name}'s Garden Report ===")
            print("Plants in garden:")

            total_growth = 0
            count_regular = 0
            count_flower = 0
            count_prize = 0

            for plant in plants:
                total_growth += 1

                if plant.__class__.__name__ == "PrizeFlower":
                    print(f"- {plant.name}: {plant.height}cm, {plant.color} "
                          f"flowers (blooming), Prize points: {plant.prize}")
                    count_prize += 1
                elif plant.__class__.__name__ == "FloweringPlant":
                    print(f"- {plant.name}: {plant.height}cm, {plant.color} "
                          f"flowers (blooming)")
                    count_flower += 1
                else:
                    print(f"- {plant.name}: {plant.height}cm")
                    count_regular += 1
            print()

            total_plants = count_regular + count_flower + count_prize

            print(f"Plants added: {total_plants}, Total growth: "
                  f"{total_growth}cm")

            print(f"Plant types: {count_regular} regular, {count_flower} "
                  f"flowering, {count_prize} prize flowers")
            print()


if __name__ == "__main__":
    print("=== Garden Management System Demo ===")
    print()

    tree = Tree("Oak Tree", 100, 1825, 50)
    flower = FloweringPlant("Rose", 25, 30, "red")
    sunflower = PrizeFlower("Sunflower", 50, 20, "yellow", 10)
    plants = [tree, flower, sunflower]

    alice_garden = GardenManager("Alice")
    for plant in plants:
        alice_garden.add_plant(plant)
    print()
    alice_garden.grow()
    print()

    alice_garden.stats.get_report(alice_garden.plants, alice_garden.owner)

    bob_garden = GardenManager("Bob")
    p1 = Plant("Bush", 90, 10)
    p2 = Plant("Grass", 2, 5)
    bob_garden.add_plant(p1)
    bob_garden.add_plant(p2)
    print()

    GardenManager.create_garden_network()
