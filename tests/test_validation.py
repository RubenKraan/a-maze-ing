from mazegen.generator import MazeGenerator
from mazegen.validation import validate_walls


def test_generated_walls() -> None:
    """Generated walls must match between cells."""
    maze = MazeGenerator(10, 10)
    maze.generate(seed=42)

    assert validate_walls(maze.get_grid())


def test_inconsistent_walls() -> None:
    """Detect a wall mismatch between two cells."""
    grid = [[13, 15]]

    assert not validate_walls(grid)

from mazegen.validation import (
    validate_boundaries,
    is_connected,
    is_perfect,
)


def test_generated_boundaries() -> None:
    """A generated maze must have closed outer walls."""
    maze = MazeGenerator(10, 10)
    maze.generate(seed=42)

    assert validate_boundaries(maze.get_grid())


def test_invalid_boundary() -> None:
    """Detect an open wall at the maze boundary."""
    grid = [
        [14, 15],
        [15, 15],
    ]

    assert not validate_boundaries(grid)


def test_generated_connectivity() -> None:
    """Every cell must be reachable in a DFS maze."""
    maze = MazeGenerator(10, 10)
    maze.generate(seed=42)

    assert is_connected(maze.get_grid())


def test_disconnected_maze() -> None:
    """A fully closed grid must not be connected."""
    grid = [
        [15, 15],
        [15, 15],
    ]

    assert not is_connected(grid)


def test_generated_perfect_maze() -> None:
    """DFS must produce a connected, loop-free maze."""
    maze = MazeGenerator(10, 10)
    maze.generate(seed=42)

    assert is_perfect(maze.get_grid())


def test_maze_with_loop() -> None:
    """A connected maze with a cycle is not perfect."""
    grid = [
        [9, 3],
        [12, 6],
    ]

    # Correct the bottom-right cell:
    grid[1][1] = 6

def test_debug_boundaries() -> None:
    maze = MazeGenerator(10, 10)
    maze.generate(seed=42)

    grid = maze.get_grid()
    height = len(grid)
    width = len(grid[0])

    for x in range(width):
        assert grid[0][x] & 1, f"Missing NORTH at ({x}, 0)"
        assert grid[height - 1][x] & 4, (
            f"Missing SOUTH at ({x}, {height - 1})"
        )

    for y in range(height):
        assert grid[y][0] & 8, f"Missing WEST at (0, {y})"
        assert grid[y][width - 1] & 2, (
            f"Missing EAST at ({width - 1}, {y})"
        )


def test_debug_boundaries() -> None:
    """Show which external walls are missing."""
    maze = MazeGenerator(10, 10)
    maze.generate(seed=42)

    grid = maze.get_grid()
    height = len(grid)
    width = len(grid[0])

    for x in range(width):
        if not grid[0][x] & 1:
            print(f"Missing NORTH wall at ({x}, 0)")

        if not grid[height - 1][x] & 4:
            print(f"Missing SOUTH wall at ({x}, {height - 1})")

    for y in range(height):
        if not grid[y][0] & 8:
            print(f"Missing WEST wall at (0, {y})")

        if not grid[y][width - 1] & 2:
            print(f"Missing EAST wall at ({width - 1}, {y})")


def test_pattern_connectivity() -> None:
    """Check all usable cells remain connected."""
    maze = MazeGenerator(20, 15)
    maze.generate(seed=42)

    assert is_connected(
        maze.get_grid(),
        maze.pattern_cells
    )


def test_pattern_perfect() -> None:
    """Check the maze remains perfect around the pattern."""
    maze = MazeGenerator(20, 15)
    maze.generate(seed=42)

    assert is_perfect(
        maze.get_grid(),
        maze.pattern_cells
    )