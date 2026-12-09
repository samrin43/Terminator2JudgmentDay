from ai.decision_making import StateMachine
from ai.pathfinding import get_next_step


class JohnConnor:
    def __init__(self, x=1, y=1):
        self.name = "John Connor"
        self.x = x
        self.y = y

        self.health = 100
        self.energy = 100
        self.alive = True

        self.ai = StateMachine(
            "seeking safety",
            ["seeking safety", "escaping", "in danger", "dead"]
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

    def choose_action(self, grid, t1000_position):
        if not self.alive:
            self.ai.transition("dead")
            return None
        distance = self.calculate_distance(
            self.get_position(),
            t1000_position
        )

        if distance <= 1:
            self.ai.transition("in danger")

        elif distance <= 5:
            self.ai.transition("escaping")

        else:
            self.ai.transition("seeking safety")

        if self.state == "in danger":
            return self.get_position()

        if self.state == "escaping":
            neighbours = grid.get_neighbours(self.x, self.y)
            if not neighbours:
                return self.get_position()

            destination = max(
                neighbours,
                key=lambda position: self.calculate_distance(
                    position, t1000_position
                )
            )
            return get_next_step(
                grid,
                self.get_position(),
                destination
            )
        safe_zone = min(
            grid.safe_zones,
            key=lambda zone: self.calculate_distance(
                self.get_position(), zone
            )
        )
        return get_next_step(
            grid,
            self.get_position(),
            safe_zone
        )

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

    def take_damage(self, damage):
        if not self.alive:
            return
        self.health = max(0, self.health - damage)
        if self.health == 0:
            self.alive = False
            self.ai.transition("dead")
            print("John Conner has been eliminated!")

    def __str__(self):
        return (
            f"{self.name} | "
            f"Position: {self.get_position()} | "
            f"Health: {self.health} | "
            f"Energy: {self.energy} | "
            f"State: {self.state}"
        )
