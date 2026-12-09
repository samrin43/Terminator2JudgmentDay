from ai.decision_making import StateMachine
from ai.pathfinding import get_next_step

class T1000:
    def __init__(self, x=18, y=18):
        self.name = "T1000 Adversary"
        self.x = x
        self.y = y

        self.health = 200
        self.energy = 100
        self.damage = 10
        self.alive = True

        self.ai = StateMachine(
            "searching",
            ["searching", "pursuing", "attacking", "destroyed"]
        )

    @property
    def state(self):
        return self.ai.get_state()

    def get_position(self):
        return self.x, self.y

    def calculate_distance(self, position1, position2):
        x1, y1 = position1
        x2, y2 = position2
        return abs(x1 - x2) + abs(y1 - y2)

    def choose_action(self, grid, john_position):
        if not self.alive:
            self.ai.transition("destroyed")
            return None
        distance = self.calculate_distance(
            self.get_position(),
            john_position
        )
        if distance <= 1:
            self.ai.transition("attacking")
            return self.get_position()
        self.ai.transition("pursuing")

        next_position = get_next_step(
            grid,
            self.get_position(),
            john_position
        )

        if next_position is None:
            self.ai.transition("searching")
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
            target.take_damage(self.damage)
            self.ai.transition("attacking")
            print("T-1000 attacked John Conner for", self.damage, "damage!")

    def take_damage(self, damage):
        if not self.alive:
            return
        self.health = max(0, self.health - damage)
        if self.health == 0:
            self.alive = False
            self.ai.transition("destroyed")
            print("T-1000 has been destroyed!")

    def __str__(self):
        return (
            f"{self.name} | "
            f"Position: {self.get_position()} | "
            f"Health: {self.health} | "
            f"Energy: {self.energy} | "
            f"State: {self.state}"
        )
