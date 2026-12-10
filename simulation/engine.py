from agents.t800 import T800


class SimulationEngine:
    def __init__(self, grid, john, t800, t1000, statistics):
        self.grid = grid
        self.john = john
        self.t800 = t800
        self.t1000 = t1000
        self.statistics = statistics

        self.agents = [john, t800, t1000]
        self.current_turn = 0
        self.running = True
        self.outcome = "Simulation in progress"

    def move_agent(self, agent, new_position):
        if new_position is None:
            return
        other_agents = [
            other for other in self.agents
            if other != agent
        ]
        if self.grid.can_agent_move(
                *new_position,
                other_agents
        ):
            agent.move(new_position)

    def record_damage(self, target, previous_health):
        damage = previous_health - target.health
        if damage > 0:
            self.statistics.record_damage(target.name, damage)
            self.statistics.record_event(f"{target.name} received {damage} damage")

    def run_turn(self):
        if not self.running:
            return
        self.current_turn += 1
        self.statistics.record_turn()
        print("\n====== TURN", self.current_turn, "======")
        self.statistics.record_event(
            f"Turn {self.current_turn} started"
        )
        if self.john.alive:
            john_next = self.john.choose_action(
                self.grid,
                self.t1000.get_position()
            )
            old_position = self.john.get_position()
            self.move_agent(self.john, john_next)
            if self.john.get_position() != old_position:
                self.statistics.record_event(
                    "John Conner moved"
                )
        if self.t800.alive:
            t800_next = self.t800.choose_action(
                self.grid,
                self.john.get_position(),
                self.t1000.get_position()
            )
            old_position = self.t800.get_position()
            self.move_agent(self.t800, t800_next)
            if self.t800.get_position() != old_position:
                self.statistics.record_event(
                    "T-800 moved"
                )
        if self.t1000.alive:
            t1000_next = self.t1000.choose_action(
                self.grid,
                self.john.get_position()
            )
            old_position = self.t1000.get_position()
            self.move_agent(self.t1000, t1000_next)
            if self.t1000.get_position() != old_position:
                self.statistics.record_event(
                    "T-1000 moved"
                )
        if self.t800.alive and self.t1000.alive:
            previous_health = self.t1000.health
            self.t800.attack(self.t1000)
            self.record_damage(
                self.t1000,
                previous_health
            )
            if self.t1000.health < previous_health:
                self.statistics.record_event(
                    "T-800 successfully attacked T-1000"
                )
        if self.t1000.alive and self.john.alive:
            previous_health = self.john.health
            self.t1000.attack(self.john)
            self.record_damage(
                self.john,
                previous_health
            )
            if self.john.health < previous_health:
                self.statistics.record_event(
                    "T-1000 successfully attacked John Conner"
                )

        if self.john.alive and john_next == self.john.get_position():
            self.john.recover_energy(5)
        if self.t800.alive and t800_next == self.t800.get_position():
            self.t800.recover_energy(5)
        if self.t1000.alive and t1000_next == self.t1000.get_position():
            self.t1000.recover_energy(5)

        print(self.john)
        print(self.t800)
        print(self.t1000)

        self.statistics.record_event(
            f"Turn {self.current_turn} completed"
        )

        self.check_outcome()

    def check_outcome(self):
        if not self.john.alive:
            self.outcome = "T-1000 victory - John Conner eliminated"
            self.running = False
            self.statistics.record_event(
                "John Conner was eliminated"
            )
        elif not self.t1000.alive:
            self.outcome = "Humanity protected - T-1000 destroyed"
            self.running = False
            self.statistics.record_event(
                "T-1000 was destroyed"
            )
        else:
            self.outcome = "Simulation in progress"

    def run(self, maximum_turns=50):
        if not isinstance(maximum_turns, int) or isinstance(maximum_turns, bool):
            raise ValueError("Maximum turns must be a positive integer")
        if maximum_turns <= 0:
            raise ValueError(
                "Maximum turns must be greater than zero"
            )
        self.statistics.record_event("Simulation started")
        while self.running and self.current_turn < maximum_turns:
            self.run_turn()
        if self.running:
            self.outcome = "Maximum number of turns reached"
            self.running = False

        self.statistics.record_event("Simulation finished")

        print("\nSIMULATION FINISHED")

        self.statistics.display(
            self.john,
            self.t800,
            self.t1000,
            self.outcome
        )
        return self.outcome
