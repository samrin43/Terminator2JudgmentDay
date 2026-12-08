class T1000:
    def __init__(self, x=18, y=18):
        self.name = "T1000 Adversary"
        self.x = x
        self.y = y

        self.health = 200
        self.energy = 100

        self.state = "searching"
        self.damage = 10
        self.alive = True

    def get_position(self):
        return self.x, self.y

    def calculate_distance(self, position1, position2):
        x1, y1 = position1
        x2, y2 = position2
        return abs(x1 - x2) + abs(y1 - y2)

    def choose_action(self, grid, john_position):
        if not self.alive:
            return None
        distance = self.calculate_distance(
            self.get_position(), john_position
        )
        if distance <= 1:
            self.state = "attacking"
            return self.get_position()

        neighbours = grid.get_neighbours(self.x, self.y)
        if not neighbours:
            return self.get_position()
        self.state = "pursuing"

        best_position = min(
            neighbours,
            key=lambda position: self.calculate_distance(
                position, john_position
            )
        )
        return best_position

    def move(self, new_position):
        if new_position is None:
            return
        self.x, self.y = new_position
        if self.energy > 0:
            self.energy -= 1

    def attack(self, target):
        if not self.alive:
            return
        distance = self.calculate_distance(
            self.get_position(),
            target.get_position()
        )
        if distance <= 1:
            target.take_damage(self.damage)
            self.state = "attacking"
            print("T-1000 attacked John Conner for", self.damage, "damage!")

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
