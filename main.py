# main.py
import time
import random
from rover import Rover
from world import World
from terrain import Terrain
from events import trigger_event
from mission import Mission
from utils import clear_screen, get_int_input, slow_print
from report import show_report
from data_manager import save_mission, show_best_missions
from config import WORLD_SIZE, DEFAULT_MAX_STEPS, DIFFICULTY_LEVELS, ROVER_TYPES

def calculate_score(rover, mission, difficulty):
    base = 2200 if mission.success else 900
    diff_bonus = 400 if difficulty == "hard" else 150 if difficulty == "normal" else 0
    return int(base + rover.samples * 145 + rover.fuel * 4.5 - rover.steps * 3.5 + diff_bonus)

def main():
    while True:
        clear_screen()
        slow_print("═" * 90)
        slow_print("          MARS ROVER SIMULATOR v4.0 - WERSJA KWALIFIKACYJNA", 0.035)
        slow_print("═" * 90)

        show_best_missions()

        name = input("\nNazwa łazika: ").strip() or "Perseverance"

        print("\nWybierz typ łazika:")
        for i, t in enumerate(ROVER_TYPES.keys(), 1):
            print(f"{i}. {t} (paliwo: {ROVER_TYPES[t]['fuel']})")
        type_idx = get_int_input("Wybór (1-3): ", 1, 1, 3) - 1
        rover_type = list(ROVER_TYPES.keys())[type_idx]

        print("\n--- Parametry misji ---")
        sx = get_int_input("X startowy: ", 0, -WORLD_SIZE, WORLD_SIZE)
        sy = get_int_input("Y startowy: ", 0, -WORLD_SIZE, WORLD_SIZE)

        print("\nPoziom trudności:")
        print("1. Easy   2. Normal   3. Hard")
        diff_choice = get_int_input("Wybór: ", 2, 1, 3)
        difficulty = ["easy", "normal", "hard"][diff_choice-1]

        fuel = get_int_input("Początkowe paliwo: ", ROVER_TYPES[rover_type]["fuel"], 50, 350)

        print("\nCel misji:")
        print("1. Dotarcie do bazy naukowej")
        print("2. Zebranie rekordowej liczby próbek")
        goal = "target" if input("Wybór (1/2): ") == "1" else "samples"

        target = None
        if goal == "target":
            tx = get_int_input("Cel X: ", 50, -WORLD_SIZE, WORLD_SIZE)
            ty = get_int_input("Cel Y: ", 45, -WORLD_SIZE, WORLD_SIZE)
            target = (tx, ty)

        rover = Rover(name, sx, sy, fuel, rover_type)
        world = World()
        terrain = Terrain()
        mission = Mission(goal, target)

        slow_print(f"\nMisja rozpoczęta: {name} ({rover_type}) na poziomie {difficulty.upper()}", 0.04)
        input("\nNaciśnij Enter, aby wystartować...")

        while rover.steps < DEFAULT_MAX_STEPS and rover.fuel > 0:
            rover.steps += 1
            clear_screen()

            print(f"╔══ KROK {rover.steps:3d} | {rover.name} | {difficulty.upper()} ═╗")
            print(f"   Pozycja: ({rover.x:3d}, {rover.y:3d})  |  Paliwo: {rover.fuel:3d}  |  Próbki: {rover.samples}")
            print("╚" + "═"*72 + "╝")

            move = input("\nKierunek [N/S/E/W] | STAY | INFO: ").strip().upper()

            if move == "INFO":
                print("Typ: {} | Odległość: {} | Osiągnięcia: {}".format(
                    rover.rover_type, rover.distance_traveled, len(rover.achievements)))
                time.sleep(2)
                continue

            dx = dy = 0
            if move == "N": dy = 1
            elif move == "S": dy = -1
            elif move == "E": dx = 1
            elif move == "W": dx = -1
            elif move == "STAY":
                rover.consume_fuel(6)
            else:
                print("Niepoprawny kierunek!")
                continue

            success, msg = rover.move(dx, dy, WORLD_SIZE)
            print(msg)

            if success and move != "STAY":
                mult = terrain.get_multiplier(rover.x, rover.y) * DIFFICULTY_LEVELS[difficulty]["fuel_mult"]
                cost = rover.consume_fuel(13, mult)
                print(f"Zużyto {cost} paliwa (mnożnik: {mult:.2f})")

            # Specjalne lokacje
            if world.is_special(rover.x, rover.y):
                loc = world.get_location(rover.x, rover.y)
                name_loc, effect, _ = loc
                if effect == 0:
                    rover.samples += 1
                    rover.add_achievement(f"Odkrycie: {name_loc}")
                    print(f"🎖️ WIELKIE ODKRYCIE! +1 próbka")
                else:
                    rover.fuel += effect
                    print(f"⚡ {name_loc} → {effect:+} paliwa")

            # Zdarzenie losowe
            if random.random() < DIFFICULTY_LEVELS[difficulty]["event_chance"]:
                event = trigger_event()
                if event:
                    ename, edesc, eeff = event
                    rover.fuel += eeff
                    print(f"🌪️ ZDARZENIE: {ename}")
                    print(f"   {edesc}")

            if mission.check_completion(rover):
                print("\n🎉 OSIĄGNIĘTO GŁÓWNY CEL MISJI!")
                rover.add_achievement("Główny cel misji osiągnięty!")
                break

            time.sleep(0.65)

        score = calculate_score(rover, mission, difficulty)
        show_report(rover, mission, sx, sy, difficulty, score)
        save_mission(rover, mission, score, difficulty)

        if input("\nNowa misja? (t/n): ").strip().lower() not in ["t", "tak"]:
            print("\nDziękujemy za grę! Powodzenia na Marsie! 🚀")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nMisja przerwana przez użytkownika.")