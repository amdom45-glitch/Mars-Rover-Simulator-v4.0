# config.py
WORLD_SIZE = 60
DEFAULT_FUEL = 140
DEFAULT_MAX_STEPS = 280

DIFFICULTY_LEVELS = {
    "easy": {"fuel_mult": 0.85, "event_chance": 0.20},
    "normal": {"fuel_mult": 1.0, "event_chance": 0.28},
    "hard": {"fuel_mult": 1.35, "event_chance": 0.38}
}

ROVER_TYPES = {
    "Standard": {"fuel": 140, "speed": 1.0},
    "Heavy": {"fuel": 190, "speed": 0.85},
    "Explorer": {"fuel": 115, "speed": 1.25}
}

SPECIAL_LOCATIONS = {
    (25, 30): ("Wielki Krater", -28, "Trudny teren"),
    (-22, 25): ("Bogate złoże hematytu", 45, "Duży bonus"),
    (42, -28): ("Odsłonięcie skalne A", 0, "Próba"),
    (-38, 48): ("Krater Hellas", -35, "Bardzo niebezpieczny"),
    (18, 45): ("Złoże siarki", 38, "Bonus"),
    (-48, -22): ("Odsłonięcie skalne B", 0, "Próba"),
    (35, 20): ("Wrak Perseverance", 25, "Bonus"),
    (-15, -40): ("Jaskinia lodowa", 32, "Bonus"),
    (55, 50): ("Szczyt Olympus Mons", 0, "Epickie odkrycie"),
    (0, 0): ("Główna baza startowa", 15, "Bezpieczna strefa"),
}