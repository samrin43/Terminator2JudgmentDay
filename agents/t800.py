class T800:
    def __init__(self, x=2, y=1):
        self.name = "T800 Guardian"
        self.x = x
        self.y = y

        self.health = 150
        self.energy = 100

        self.state = "protecting"
        self.current_target = "John Connor"
        self.alive = True

    def get_position(self):
        return self.x, self.y
    def calculate_distance(self, position1, position2):
        x1, y1 = position1
        x2, y2 = position2
        return abs(x1 - x2) + abs(y1 - y2)

    def choose_action(self, grid, john_position, t1000_position):
        if not self.alive:
            return None
        neighbours = grid.get_neighbours(self.x, self.y)
        if not neighbours:
            return self.get_position()
        threat_distance = self.calculate_distance(
            self.get_position(), t1000_position
        )

        if threat_distance <= 6:
            self.state = "intercepting"
            self.current_target = "T-1000"
            target = t1000_position
        else:
            self.state = "protecting"
            self.current_target = "John Connor"
            target = john_position
        best_position = min(
            neighbours,
            key=lambda position: self.calculate_distance(
                position, target
            )
        )
        return best_position
    def move(self, new_position):
        if new_position is None:
            return
        self.x, self.y = new_position
        if self.energy > 0:
            self.energy -= 1
    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.alive = False
            self.state = "destroyed"

    def __str__(self):
        return (
            f"{self.name} | "
            f"Position: {self.get_position()} | "
            f"Health: {self.health} | "
            f"Energy: {self.energy} | "
            f"State: {self.state}"
        )