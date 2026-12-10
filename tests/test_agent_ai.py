import unittest

from environment.grid import Grid

from agents.john_connor import JohnConnor
from agents.t800 import T800
from agents.t1000 import T1000

from simulation.statistics import SimulationStatistics
from simulation.engine import SimulationEngine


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

    def test_t800_attacks_t1000(self):
        self.t800.x = 5
        self.t800.y = 5
        self.t1000.x = 6
        self.t1000.y = 5
        self.t800.attack(self.t1000)
        self.assertEqual(self.t1000.health, 175)

    def test_john_cannot_take_damage_after_death(self):
        self.john.take_damage(100)
        self.john.take_damage(20)
        self.assertEqual(self.john.health, 0)
        self.assertFalse(self.john.alive)

    def test_t800_cannot_take_damage_after_destruction(self):
        self.t800.take_damage(150)
        self.t800.take_damage(20)
        self.assertEqual(self.t800.health, 0)
        self.assertFalse(self.t800.alive)

    def test_t1000_destroyed_by_damage(self):
        self.t1000.take_damage(200)
        self.assertEqual(self.t1000.health, 0)
        self.assertFalse(self.t1000.alive)
        self.assertEqual(self.t1000.state, "destroyed")

    def test_john_loses_energy_when_moving(self):
        self.john.move((1, 2))
        self.assertEqual(self.john.energy, 99)

    def test_t800_recovers_energy(self):
        self.t800.energy = 80
        self.t800.recover_energy(10)
        self.assertEqual(self.t800.energy, 90)

    def test_t1000_energy_cannot_exceed_maximum(self):
        self.t1000.energy = 95
        self.t1000.recover_energy(10)
        self.assertEqual(self.t1000.energy, 100)

    def test_agent_cannot_move_without_energy(self):
        self.john.energy = 0
        original_position = self.john.get_position()
        self.john.move((1, 2))
        self.assertEqual(self.john.get_position(), original_position)

    def test_agents_cannot_occupy_same_position(self):
        agents = [self.john, self.t800, self.t1000]
        self.assertTrue(self.grid.is_position_occupied(2, 1, agents))

    def test_agent_cannot_move_into_occupied_position(self):
        agents = [self.john, self.t800, self.t1000]
        self.assertFalse(self.grid.can_agent_move(2, 1, agents))

    def test_destroyed_agent_does_not_block_position(self):
        self.t800.take_damage(150)
        agents = [self.john, self.t800, self.t1000]
        self.assertFalse(self.grid.is_position_occupied(2, 1, agents))

    def test_statistics_records_turns(self):
        stats = SimulationStatistics()
        stats.record_turn()
        stats.record_turn()
        self.assertEqual(stats.truns_completed, 2)

    def test_statistics_records_damage(self):
        stats = SimulationStatistics()
        stats.record_damage("John Conner", 10)
        self.assertEqual(stats.john_damage_taken, 10)

    def test_statistics_records_events(self):
        stats = SimulationStatistics()
        stats.record_event("Simulation started")
        self.assertEqual(stats.events, ["Simulation started"])

    def test_john_energy_recovery(self):
        self.john.energy = 50
        self.john.recover_energy(5)
        self.assertEqual(self.john.energy, 55)

    def test_t800_energy_recovery_limit(self):
        self.t800.energy = 98
        self.t800.recover_energy(5)
        self.assertEqual(self.t800.energy, 100)

    def test_destroyed_agent_cannot_recover_energy(self):
        self.t1000.energy = 50
        self.t1000.take_damage(200)
        self.t1000.recover_energy(10)
        self.assertEqual(self.t1000.energy, 50)

    def test_john_death_ends_simulation(self):
        stats = SimulationStatistics()
        engine = SimulationEngine(
            self.grid,
            self.john,
            self.t800,
            self.t1000,
            stats
        )
        self.john.take_damage(100)
        engine.check_outcome()
        self.assertFalse(engine.running)
        self.assertIn("John Conner eliminated", engine.outcome)

    def test_t1000_destruction_ends_simulation(self):
        stats = SimulationStatistics()
        engine = SimulationEngine(
            self.grid,
            self.john,
            self.t800,
            self.t1000,
            stats
        )
        self.t1000.take_damage(200)
        engine.check_outcome()
        self.assertFalse(engine.running)
        self.assertIn("T-1000 destroyed", engine.outcome)

    def test_invalid_turn_limit(self):
        stats = SimulationStatistics()
        engine = SimulationEngine(
            self.grid,
            self.john,
            self.t800,
            self.t1000,
            stats
        )
        with self.assertRaises(ValueError):
            engine.run(maximum_turns=0)

if __name__ == "__main__":
    unittest.main()
