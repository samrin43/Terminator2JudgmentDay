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
        if self.john.alive:
            john_next = self.john.choose_action(
                self.grid,
                self.t1000.get_position()
            )
            self.move_agent(self.john, john_next)
        if self.t800.alive:
            t800_next = self.t800.choose_action(
                self.grid,
                self.john.get_position(),
                self.t1000.get_position()
            )
            self.move_agent(self.t800, t800_next)
        if self.t1000.alive:
            t1000_next = self.t1000.choose_action(
                self.grid,
                self.john.get_position()
            )
            self.move_agent(self.t1000, t1000_next)
        if self.t800.alive and self.t1000.alive:
            previous_health = self.t1000.health
            self.t800.attack(self.t1000)
            self.record_damage(
                self.t1000,
                previous_health
            )
        if self.t1000.alive and self.john.alive:
            previous_health = self.john.health
            self.t1000.attack(self.john)
            self.record_damage(
                self.john,
                previous_health
            )
        print(self.john)
        print(self.t800)
        print(self.t1000)

        self.check_outcome()

    def check_outcome(self):
        if not self.john.alive:
            self.outcome = "T-1000 victory - John Conner eliminated"
            self.running = False
        elif not self.t1000.alive:
            self.outcome = "Humanity protected - T-1000 destroyed"
            self.running = False

    def run(self, maximum_turns=50):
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
