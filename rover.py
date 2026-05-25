# rover.py
class Rover:
    def __init__(self, name: str, x: int, y: int, fuel: int, rover_type="Standard"):
        self.name = name
        self.x = x
        self.y = y
        self.fuel = fuel
        self.samples = 0
        self.steps = 0
        self.distance_traveled = 0
        self.achievements = []
        self.rover_type = rover_type

    def move(self, dx: int, dy: int, world_size=60):
        new_x = self.x + dx
        new_y = self.y + dy
        if abs(new_x) > world_size or abs(new_y) > world_size:
            return False, "❌ Osiągnięto granicę Marsa!"
        self.x, self.y = new_x, new_y
        self.distance_traveled += 1
        return True, "Ruch wykonany pomyślnie."

    def consume_fuel(self, base: int, multiplier: float = 1.0):
        cost = int(base * multiplier)
        self.fuel = max(0, self.fuel - cost)
        return cost

    def add_achievement(self, text: str):
        if text not in self.achievements:
            self.achievements.append(text)