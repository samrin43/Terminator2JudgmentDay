from environment.grid import Grid

from agents.john_connor import JohnConnor
from agents.t800 import T800
from agents.t1000 import T1000
from simulation.engine import SimulationEngine
from simulation.statistics import SimulationStatistics

def main():
    print("============================")
    print(" TERMINATOR 2: JUDGMENT DAY ")
    print(" MULTI-AGENT AI SIMULATION  ")
    print("============================")

    grid = Grid(20, 20)

    john = JohnConnor(1, 1)
    t800 = T800(2, 1)
    t1000 = T1000(18, 18)

    statistics = SimulationStatistics()

    print("\nINITIAL AGENT INFORMATION")
    print(john)
    print(t800)
    print(t1000)

    engine = SimulationEngine(
        grid,
        john,
        t800,
        t1000,
        statistics
    )
    engine.run(maximum_turns=50)

if __name__ == "__main__":
    main()
