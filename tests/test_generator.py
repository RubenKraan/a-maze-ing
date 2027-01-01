import pytest

from mazegen.generator import MazeGenerator
from mazegen.pattern import create_pattern

def test_grid_dimensions() -> None:
    """Check that the grid has the correct dimensions."""
    maze = MazeGenerator(5, 3)

    assert len(maze.grid) == 3
    assert all(len(row) == 5 for row in maze.grid)


def test_all_walls_closed() -> None:
    """Check that every cell initially has four walls."""
    maze = MazeGenerator(4, 4)

    for row in maze.grid:
        for cell in row:
            assert cell == 15


def test_get_grid() -> None:
    """Check that get_grid returns the expected grid."""
    maze = MazeGenerator(2, 2)

    expected = [
        [15, 15],
        [15, 15],
    ]

    assert maze.get_grid() == expected


@pytest.mark.parametrize(
    "width, height",
    [
        (1, 1),
        (2, 3),
        (10, 5),
        (20, 15),
    ],
)
def test_different_dimensions(width: int, height: int) -> None:
    """Check grid creation with different dimensions."""
    maze = MazeGenerator(width, height)

    assert len(maze.grid) == height
    assert all(len(row) == width for row in maze.grid)


def test_rows_are_independent() -> None:
    """Check that modifying one row doesn't modify another."""
    maze = MazeGenerator(3, 3)

    maze.grid[0][0] = 0

    assert maze.grid[0][0] == 0
    assert maze.grid[1][0] == 15
    assert maze.grid[2][0] == 15


@pytest.mark.parametrize(
    "width, height",
    [
        (0, 5),
        (5, 0),
        (-1, 5),
        (5, -1),
    ],
)
def test_invalid_dimensions(width: int, height: int) -> None:
    """Check that invalid dimensions are rejected."""
    with pytest.raises(ValueError):
        MazeGenerator(width, height)


def test_neighbors() -> None:
    maze = MazeGenerator(3, 3)

    assert len(maze.get_neighbors(1, 1)) == 4
    assert len(maze.get_neighbors(0, 0)) == 2
    assert len(maze.get_neighbors(1, 0)) == 3


def test_remove_east_wall() -> None:
    maze = MazeGenerator(2, 1)

    maze.remove_wall(0, 0, 1, 0)

    assert maze.grid[0][0] == 13
    assert maze.grid[0][1] == 7


def test_invalid_wall_removal() -> None:
    maze = MazeGenerator(3, 3)

    with pytest.raises(ValueError):
        maze.remove_wall(0, 0, 2, 2)


def test_seed_reproducibility() -> None:
    """The same seed must produce the same maze."""
    maze1 = MazeGenerator(10, 10)
    maze2 = MazeGenerator(10, 10)

    maze1.generate(seed=42)
    maze2.generate(seed=42)

    assert maze1.get_grid() == maze2.get_grid()


def test_generate_resets_grid() -> None:
    """Generating again must reset the maze."""
    maze = MazeGenerator(10, 10)

    maze.generate(seed=42)
    first = [row.copy() for row in maze.get_grid()]

    maze.generate(seed=42)

    assert maze.get_grid() == first




def test_pattern_creation() -> None:
    """Check that the 42 pattern is generated."""
    cells = create_pattern(20, 15)

    assert len(cells) > 0


def test_pattern_too_small() -> None:
    """Small mazes cannot contain the pattern."""
    assert create_pattern(5, 5) == set()


def test_pattern_cells_closed() -> None:
    """All pattern cells must remain fully closed."""
    maze = MazeGenerator(20, 15)
    maze.generate(seed=42)

    for x, y in maze.pattern_cells:
        assert maze.grid[y][x] == 15
