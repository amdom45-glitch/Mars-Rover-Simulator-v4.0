# report.py
def show_report(rover, mission, start_x, start_y, difficulty, score):
    print("\n" + "═" * 85)
    print("                  RAPORT KOŃCOWY MISJI MARS ROVER v4.0")
    print("═" * 85)

    print(f"Łazik:                    {rover.name} ({rover.rover_type})")
    print(f"Poziom trudności:         {difficulty.upper()}")
    print(f"Start:                    ({start_x}, {start_y})")
    print(f"Koniec:                   ({rover.x}, {rover.y})")
    print(f"Wykonane kroki:           {rover.steps}")
    print(f"Przebyta odległość:       {rover.distance_traveled}")
    print(f"Pozostałe paliwo:         {rover.fuel}")
    print(f"Zebrane próbki:           {rover.samples}")

    print("\nOsiągnięcia:")
    for ach in rover.achievements:
        print(f"   ✓ {ach}")

    print("\nWYNIK MISJI:")
    if mission.success:
        print("🏆 LEGENDARNY SUKCES — Dotarto do celu głównego!")
    elif rover.samples >= 12:
        print("🥇 WYJĄTKOWA EKSPEDYCJA")
    elif rover.fuel <= 0:
        print("❌ Misja zakończona awaryjnie (brak paliwa)")
    else:
        print("✅ Misja zakończona pomyślnie")

    print(f"\nOCENA KOŃCOWA: {int(score)} punktów")
    print("═" * 85)