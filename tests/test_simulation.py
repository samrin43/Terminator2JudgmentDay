import unittest

from environment.grid import Grid

from agents.john_connor import JohnConnor
from agents.t800 import T800
from agents.t1000 import T1000

from simulation.statistics import SimulationStatistics
from simulation.engine import SimulationEngine

class TestSimulationScenarios(unittest.TestCase):
    def setUp(self):
        self.grid = Grid(20, 20)
        self.john = JohnConnor(1, 1)
        self.t800 = T800(2, 1)
        self.t1000 = T1000(18, 18)

        self.statistics = SimulationStatistics()
        self.engine = SimulationEngine(
            self.grid,
            self.john,
            self.t800,
            self.t1000,
            self.statistics
        )

    def test_john_eliminated_scenario(self):
        self.john.take_damage(100)
        outcome = self.engine.run(maximum_turns=10)
        self.assertIn("John Conner eliminated", outcome)

    def test_t1000_destroyed_scenario(self):
        self.t1000.take_damage(200)
        outcome = self.engine.run(maximum_turns=10)
        self.assertIn("T-1000 destroyed", outcome)

    def test_maximum_turn_scenario(self):
        outcome = self.engine.run(maximum_turns=1)
        self.assertEqual( outcome, "Maximum number of turns reached")
        self.assertEqual(self.engine.current_turn, 1)

    def test_agent_cannot_move_outside_grid(self):
        original_position = self.john.get_position()
        self.assertFalse(self.grid.can_agent_move(
            -1, 5,
            [self.t800, self.t1000])
        )
        self.assertEqual(
            self.john.get_position(),
            original_position)

    def test_agent_cannot_move_into_obstacle(self):
        self.assertFalse(self.grid.can_agent_move(
            3, 3,
            [self.john, self.t800, self.t1000])
        )

    def test_pathfinding_invalid_destination(self):
        from ai.pathfinding import find_path
        path = find_path(
            self.grid,
            (1, 1),
            (3, 3)
        )
        self.assertIsNone(path)

    def test_agent_health_cannot_be_negative(self):
        self.john.take_damage(200)
        self.assertEqual(self.john.health, 0)
        self.assertFalse(self.john.alive)

    def test_negative_turn_limit_rejected(self):
        with self.assertRaisesRegex(ValueError, "Maximum turns must be greater than zero"):
            self.engine.run(maximum_turns=-5)


if __name__ == "__main__":
    unittest.main()