# terrain.py
import random

TERRAIN_TYPES = {
    "plain": {"fuel_mult": 1.0, "desc": "Równina"},
    "rocky": {"fuel_mult": 1.65, "desc": "Teren skalisty"},
    "sandy": {"fuel_mult": 1.45, "desc": "Piach"},
    "crater": {"fuel_mult": 2.1, "desc": "Krater"},
}

class Terrain:
    def __init__(self):
        self.map = {}

    def get_terrain_at(self, x: int, y: int):
        if (x, y) not in self.map:
            self.map[(x, y)] = random.choice(list(TERRAIN_TYPES.keys()))
        return self.map[(x, y)]

    def get_multiplier(self, x: int, y: int):
        terrain = self.get_terrain_at(x, y)
        return TERRAIN_TYPES[terrain]["fuel_mult"]