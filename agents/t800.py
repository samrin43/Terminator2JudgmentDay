from ai.decision_making import StateMachine
from ai.pathfinding import get_next_step

class T800:
    def __init__(self, x=2, y=1):
        self.name = "T800 Guardian"
        self.x = x
        self.y = y

        self.health = 150
        self.energy = 100
        self.alive = True
        self.ai = StateMachine(
            "protecting",
            ["protecting", "intercepting", "destroyed"]
        )

        self.current_target = "John Connor"

    @property
    def state(self):
        return self.ai.get_state()

    def get_position(self):
        return self.x, self.y

    def calculate_distance(self, position1, position2):
        x1, y1 = position1
        x2, y2 = position2
        return abs(x1 - x2) + abs(y1 - y2)

    def choose_action(self, grid, john_position, t1000_position):
        if not self.alive:
            self.ai.transition("destroyed")
            return None
        threat_distance = self.calculate_distance(
            self.get_position(),
            t1000_position
        )

        if threat_distance <= 6:
            self.ai.transition("intercepting")
            self.current_target = "T-1000"
            john_x, john_y = john_position
            t1000_x, t1000_y = t1000_position
            direction_x = john_x - t1000_x
            direction_y = john_y - t1000_y
            if abs(direction_x) >= abs(direction_y):
                target = (
                    john_x - (1 if direction_x > 0 else -1),
                    john_y
                )
            else:
                target = (
                    john_x,
                    john_y - (1 if direction_y > 0 else -1)
                )
            if not grid.is_walkable(*target):
                target = john_position
        else:
            self.ai.transition("protecting")
            self.current_target = "John Connor"
            target = john_position
        next_position = get_next_step(
            grid,
            self.get_position(),
            target
        )
        if next_position is None:
            return self.get_position()
        return next_position

    def move(self, new_position):
        if not self.alive or new_position is None:
            return
        if new_position == self.get_position():
            return
        if self.energy <= 0:
            return

        self.x, self.y = new_position
        self.energy = max(0, self.energy - 1)

    def recover_energy(self, amount=5):
        if self.alive:
            self.energy = min(100, self.energy + amount)

    def attack(self, target):
        if not self.alive or not target.alive:
            return
        distance = self.calculate_distance(
            self.get_position(),
            target.get_position()
        )
        if distance <= 1:
            damage = 25
            target.take_damage(damage)
            print(
                "T-800 attacked T-1000 for",
                damage,
                "damage"
            )

    def take_damage(self, damage):
        if not self.alive:
            return
        self.health = max(0, self.health - damage)
        if self.health == 0:
            self.alive = False
            self.ai.transition("destroyed")
            print("T-800 has been destroyed!")

    def __str__(self):
        return (
            f"{self.name} | "
            f"Position: {self.get_position()} | "
            f"Health: {self.health} | "
            f"Energy: {self.energy} | "
            f"State: {self.state} | "
            f"Target: {self.current_target}"
        )
