# mission.py
class Mission:
    def __init__(self, goal_type: str, target=None):
        self.goal_type = goal_type
        self.target = target
        self.success = False

    def check_completion(self, rover):
        if self.goal_type == "target" and self.target:
            if (rover.x, rover.y) == self.target:
                self.success = True
                return True
        return False