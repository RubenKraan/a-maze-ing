import sys

from app.renderer import render_maze
from app.config_parser import parse_config
from mazegen.generator import MazeGenerator
from mazegen.solver import seek, trace
from mazegen.validation import (
    validate_walls,
    validate_boundaries,
    is_connected,
    is_perfect,
)


def main() -> None:
    """Load configuration, generate and validate a maze."""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        return

    try:
        config = parse_config(sys.argv[1])

        maze = MazeGenerator(config.width, config.height)
        maze.generate(seed=config.seed)

        grid = maze.get_grid()
        pattern_cells = maze.pattern_cells
        path = seek(grid, config.entry, config.exit)
        path_cells = trace(config.entry, path)

        print("=== A-Maze-ing ===")
        print(f"Size: {config.width}x{config.height}")
        print(f"Entry: {config.entry}")
        print(f"Exit: {config.exit}")
        print(f"Perfect requested: {config.perfect}")
        print()

        print("Generated maze in hex:")
        for row in grid:
            print("".join(f"{cell:X}" for cell in row))

        print("Generated maze:")
        render_maze(
            grid,
            config.entry,
            config.exit,
            pattern_cells,
            path_cells,
        )

        print()
        print("=== Validation ===")
        print(f"Walls consistent: {validate_walls(grid)}")
        print(f"Boundaries closed: {validate_boundaries(grid)}")
        print(
            "All usable cells connected: "
            f"{is_connected(grid, pattern_cells)}"
        )
        print(
            "Perfect maze: "
            f"{is_perfect(grid, pattern_cells)}"
        )

    except (OSError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
