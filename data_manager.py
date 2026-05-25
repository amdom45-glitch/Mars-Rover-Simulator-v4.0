# data_manager.py
import json
import os
from datetime import datetime

FILE_NAME = "mission_history.json"

def save_mission(rover, mission, score, difficulty):
    try:
        data = []
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                data = json.load(f)

        entry = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "rover_name": rover.name,
            "type": rover.rover_type,
            "difficulty": difficulty,
            "steps": rover.steps,
            "samples": rover.samples,
            "fuel_left": rover.fuel,
            "distance": rover.distance_traveled,
            "score": int(score),
            "success": mission.success
        }
        data.append(entry)
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(data[-25:], f, indent=2, ensure_ascii=False)
    except:
        pass

def show_best_missions():
    try:
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                data = json.load(f)
            print("\n--- 🏆 NAJLEPSZE MISJE ---")
            for i, m in enumerate(sorted(data, key=lambda x: x["score"], reverse=True)[:5], 1):
                status = "✅" if m["success"] else "❌"
                print(f"{i}. {status} {m['rover_name']} | {m['score']} pkt | {m['samples']} próbek | {m['date']}")
    except:
        pass