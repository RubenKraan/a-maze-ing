import sys

from app.config_parser import parse_config
from mazegen.generator import MazeGenerator


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python a_maze_ing.py config.txt")
        return

    try:
        config = parse_config(sys.argv[1])

        maze = MazeGenerator(
            config.width,
            config.height
        )
        maze.generate(seed=config.seed)

        print("Configuration loaded successfully!")
        print(f"Maze size: {config.width}x{config.height}")

        for row in maze.get_grid():
            print(" ".join(f"{cell:X}" for cell in row))

    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        return

    print("configuration loaded successfully!")
    print(f"Width: {config.width}")
    print(f"Height: {config.height}")
    print(f"Entry: {config.entry}")
    print(f"Exit: {config.exit}")
    print(f"Perfect: {config.perfect}")
    print(f"Seed: {config.seed}")


if __name__ == "__main__":
    main()
