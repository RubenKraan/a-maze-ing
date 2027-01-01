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


