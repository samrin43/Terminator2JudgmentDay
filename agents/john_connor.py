class JohnConnor:
    def __init__(self, x=1, y=1):
        self.name = "John Connor"
        self.x = x
        self.y = y

        self.health = 100
        self.energy = 100
        self.state = "wandering"
        self.alive = True

    def get_position(self):
        return self.x, self.y

    def calculate_distance(self, position1, position2):
        x1, y1 = position1
        x2, y2 = position2
        return abs(x1 - x2) + abs(y1 - y2)

    def choose_action(self, grid, t1000_position):
        if not self.alive:
            return None
        current_position = self.get_position()
        threat_distance = self.calculate_distance(
            current_position, t1000_position
        )

        neighbours = grid.get_neighbours(self.x, self.y)
        if not neighbours:
            return current_position
        safe_zone = min(
            grid.safe_zones,
            key=lambda zone: self.calculate_distance(
                current_position, zone
            )
        )

        if threat_distance <= 5:
            self.state = "escaping"

            best_position = max(
                neighbours,
                key=lambda position: (
                    self.calculate_distance(
                        position, t1000_position
                    ) * 2
                    - self.calculate_distance(
                    position, safe_zone
                    ) * 0.5
                )
            )
            return best_position
        else:
            self.state = "seeking safety"
            best_position = min(
                neighbours,
                key=lambda position: self.calculate_distance(
                    position, safe_zone
                )
            )
            return best_position

    def move(self, new_position):
        if new_position is None:
            return
        self.x, self.y = new_position
    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.alive = False
    def __str__(self):
        return (
            f"{self.name} | "
            f"Position: {self.get_position()} | "
            f"Health: {self.health} | "
            f"State: {self.state}"
        )