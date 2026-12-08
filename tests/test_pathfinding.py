import unittest

from environment.grid import Grid
from ai.pathfinding import find_path, get_next_step

class TestFindPath(unittest.TestCase):
    def setUp(self):
        self.grid = Grid(20, 20)

    def test_path_exists(self):
        path = find_path(self.grid, (1, 1), (10, 10))
        self.assertIsNotNone(path)

    def test_path_starts_correctly(self):
        path = find_path(self.grid, (1, 1), (10, 10))
        self.assertEqual(path[0], (1, 1))

    def test_path_reaches_destination(self):
        path = find_path(self.grid, (1, 1), (10, 10))
        self.assertEqual(path[-1], (10, 10))

    def test_path_avoids_obstacles(self):
        path = find_path(self.grid, (1, 1), (10, 10))
        for position in path:
            x, y = position
            self.assertTrue(self.grid.is_walkable(x, y))

    def test_invalid_destination(self):
        path = find_path(self.grid, (1, 1), (3, 3))
        self.assertIsNone(path)

    def test_next_step(self):
        step = get_next_step(self.grid, (1, 1), (10, 10))
        self.assertIn(step, self.grid.get_neighbours(1, 1))

    def test_same_start_and_goal(self):
        path = find_path(self.grid, (1, 1), (1, 1))
        self.assertEqual(path, [(1, 1)])

if __name__ == "__main__":
    unittest.main()