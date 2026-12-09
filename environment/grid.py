class Grid:
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height

        self.cells = [
            ["." for x in range(width)]
            for y in range(height)
        ]

        self.safe_zones = [(1, 18), (18, 1)]

        self.create_roads()
        self.create_obstacles()
        self.create_safe_zones()

    def create_roads(self):
        for x in range(self.width):
            self.cells[5][x] = "="
            self.cells[14][x] = "="

        for y in range(self.height):
            self.cells[y][9] = "-"

    def create_obstacles(self):
        obstacles = [
            # 1
            (3, 3), (4, 3), (5, 3),
            (3, 4), (4, 4), (5, 4),

            # 2
            (12, 2), (13, 2), (14, 2),
            (12, 3), (13, 3), (14, 3),

            # 3
            (3, 9), (4, 9), (5, 9),
            (3, 10), (4, 10), (5, 10),

            # 4
            (13, 9), (14, 9), (15, 9),
            (13, 10), (14, 10), (15, 10),

            # 5
            (6, 16), (7, 16), (8, 16),
            (6, 17), (7, 17), (8, 17),
        ]

        for x, y in obstacles:
            if self.is_inside(x, y):
                self.cells[y][x] = "#"

    def create_safe_zones(self):
        for x, y in self.safe_zones:
            self.cells[y][x] = "5"

    def is_inside(self, x, y):
        return (
                0 <= x < self.width
                and 0 <= y < self.height
        )

    def is_walkable(self, x, y):
        if not self.is_inside(x, y):
            return False
        return self.cells[y][x] != "#"

    def is_position_occupied(self, x, y, agents):
        for agent in agents:
            if not agent.alive:
                continue
            if agent.get_position() == (x, y):
                return True
        return False

    def can_agent_move(self, x, y, agents):
        if not self.is_walkable(x, y):
            return False
        if self.is_position_occupied(x, y, agents):
            return False
        return True

    def get_neighbours(self, x, y):
        directions = [
            (0, -1),
            (0, 1),
            (-1, 0),
            (1, 0),
        ]

        neighbours = []
        for dx, dy in directions:
            new_x = x + dx
            new_y = y + dy

            if self.is_walkable(new_x, new_y):
                neighbours.append((new_x, new_y))
        return neighbours

    def display(self):
        print("\nTERMINATOR 2 - SIMULATION ENVIRONMENT")
        print("-" * 45)

        for row in self.cells:
            print(" ".join(row))

        print("-" * 45)
        print("Grid size:", self.width, "x", self.height)
        print("Safe zones:", len(self.safe_zones))
        print("Legend: .Open | #Obstacle | =Road | S Safe zone")
