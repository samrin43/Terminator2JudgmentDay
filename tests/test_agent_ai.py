import unittest
from environment.grid import Grid
from agents.john_connor import JohnConnor
from agents.t800 import T800
from agents.t1000 import T1000

class TestAgentsAI(unittest.TestCase):
    def setUp(self):
        self.grid = Grid(20, 20)
        self.john = JohnConnor(1, 1)
        self.t800 = T800(2, 1)
        self.t1000 = T1000(18, 18)

    def test_john_uses_decision_states(self):
        self.john.choose_action(
            self.grid,
            self.t1000.get_position()
        )
        self.assertEqual(
            self.john.state,
            "seeking safety"
        )
    def test_john_detects_threats(self):
        self.john.choose_action(
            self.grid,
            (3, 1)
        )

        self.assertEqual(
            self.john.state,
            "escaping"
        )

    def test_t800_protects_john(self):
        self.t800.choose_action(
            self.grid,
            self.john.get_position(),
            self.t1000.get_position()
        )
        self.assertEqual(
            self.t800.state,
            "protecting"
        )

    def test_t800_intercepts_threat(self):
        self.t800.choose_action(
            self.grid,
            self.john.get_position(),
            (3, 1)
        )
        self.assertEqual(
            self.t800.state,
            "intercepting"
        )

    def test_t1000_pursues_john(self):
        self.t1000.choose_action(
            self.grid,
            self.john.get_position()
        )
        self.assertEqual(
            self.t1000.state,
            "pursuing"
        )

    def test_agent_health(self):
        self.john.take_damage(20)
        self.assertEqual(self.john.health, 80)

    def test_destroyed_agents(self):
        self.t800.take_damage(150)
        self.assertFalse(self.t800.alive)
        self.assertEqual(self.t800.state, "destroyed")

if __name__ == "__main__":
    unittest.main()
