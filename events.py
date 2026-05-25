# events.py
import random

RANDOM_EVENTS = [
    ("Burza pyłowa", "Widoczność prawie zerowa.", -24),
    ("Rozbłysk słoneczny", "Uszkodzenie elektroniki.", -19),
    ("Czysta noc", "Maksymalne naładowanie paneli.", 38),
    ("Znalezisko archeologiczne", "Niezwykłe formacje skalne.", 28),
    ("Uszkodzenie koła", "Zmniejszona mobilność.", -16),
    ("Zasoby lodu", "Możliwość produkcji paliwa.", 34),
    ("Sejsmiczne drgania", "Małe przemieszczenie łazika.", 0),
    ("Silny wiatr", "Przesunięcie o jedno pole.", 0),
]

def trigger_event():
    if random.random() < 0.30:
        return random.choice(RANDOM_EVENTS)
    return None