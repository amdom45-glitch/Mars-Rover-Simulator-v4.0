# world.py
from config import SPECIAL_LOCATIONS

class World:
    def __init__(self):
        self.locations = SPECIAL_LOCATIONS.copy()

    def get_location(self, x: int, y: int):
        return self.locations.get((x, y))

    def is_special(self, x: int, y: int):
        return (x, y) in self.locations