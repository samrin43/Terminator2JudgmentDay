import unittest
from ai.decision_making import StateMachine

class TestStateMachine(unittest.TestCase):
    def setUp(self):
        self.machine = StateMachine(
            "protecting",
            [
                "protecting",
                "intercepting",
                "destroyed"
            ]
        )

    def test_initial_state(self):
        self.assertEqual(
            self.machine.get_state(),
            "protecting"
        )

    def test_valid_transition(self):
        result = self.machine.transition("intercepting")
        self.assertTrue(result)
        self.assertEqual(
            self.machine.get_state(),
            "intercepting"
        )

    def test_invalid_transition(self):
        with self.assertRaises(ValueError):
            self.machine.transition("flying")

    def test_state_history(self):
        self.machine.transition("intercepting")
        self.machine.transition("destroyed")

        self.assertEqual(
            self.machine.get_history(),
            [
                "protecting",
                "intercepting",
                "destroyed"
            ]
        )
    def test_same_state_no_change(self):
        result = self.machine.transition("protecting")
        self.assertFalse(result)
        self.assertEqual(
            len(self.machine.get_history()),
            1
        )
    def test_history_is_independent_copy(self):
        history = self.machine.get_history()
        history.append("destroyed")
        self.assertEqual(
            self.machine.get_history(),
            ["protecting"]
        )
if __name__ == "__main__":
    unittest.main()