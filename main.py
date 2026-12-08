from environment.grid import Grid

from agents.john_connor import JohnConnor
from agents.t800 import T800
from agents.t1000 import T1000

def main():
    print("============================")
    print(" TERMINATOR 2: JUDGMENT DAY ")
    print(" MULTI-AGENT AI SIMULATION  ")
    print("============================")

    grid = Grid(20, 20)

    john = JohnConnor(1, 1)
    t800 = T800(2, 1)
    t1000 = T1000(18, 18)

    print("\nAll agents created successfully!")
    print("\nINITIAL AGENT INFORMATION")

    print(john)
    print(t800)
    print(t1000)

    print("\nSTARTING SIMULATION")

    for turn in range(1, 6):
        print("\n======TURN", turn, "======")

        john_next = john.choose_action(
            grid,
            t1000.get_position()
        )
        john.move(john_next)
        t800_next = t800.choose_action(
            grid,
            john.get_position(),
            t1000.get_position()
        )
        t800.move(t800_next)
        t1000_next = t1000.choose_action(
            grid,
            john.get_position()
        )
        t1000.move(t1000_next)
        t1000.attack(john)

        print(john)
        print(t800)
        print(t1000)

        if not john.alive:
            print("\nJohn Conner has been eliminated!")
            break
        if not t1000.alive:
            print("\nThe T-1000 has been destroyed!")
            break

    print("\nSIMULATION TEST FINISHED")

if __name__ == "__main__":
    main()
