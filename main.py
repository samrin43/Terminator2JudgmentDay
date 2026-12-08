from environment.grid import Grid

def main():
    print("============================")
    print(" TERMINATOR 2: JUDGMENT DAY ")
    print(" MULTI-AGENT AI SIMULATION  ")
    print("============================")

    environment = Grid(20, 20)
    environment.display()
    print("\nTesting environment boundaries")

    print("Position (0, 0):", environment.is_inside(0, 0))
    print("Position (19, 19):", environment.is_inside(19, 19))
    print("Position (20, 20):", environment.is_inside(20, 20))

    print("\nTesting obstacles:")

    print("Position (3, 3) walkable:", environment.is_walkable(3, 3))
    print("Position (1, 1) walkable:", environment.is_walkable(1, 1))

    print("\nAvailable movements from (1, 1):")

    print(environment.get_neighbors(1, 1))
    print("\nEnvironment initialised successfully!")

if __name__ == "__main__":
    main()
