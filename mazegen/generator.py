import random

from .pattern import create_pattern


class MazeGenerator:
    def __init__(self, width: int, height: int) -> None:

        if width <= 0 or height <= 0:
            raise ValueError("Width and height must be positive integers")

        self.width = width
        self.height = height
        self.grid = [
            [
                15 for _ in range(width)
            ]
            for _ in range(height)
        ]

    def get_grid(self) -> list[list[int]]:
        return self.grid

    def get_neighbors(self, x: int, y: int) -> list[tuple[int, int]]:
        neighbors = []

        directions = [
            (-1, 0),  # Up
            (1, 0),   # Down
            (0, -1),  # Left
            (0, 1),   # Right
        ]

        for dx, dy in directions:
            nx = x + dx
            ny = y + dy

            if 0 <= nx < self.width and 0 <= ny < self.height:
                neighbors.append((nx, ny))
        return neighbors

    def remove_wall(
        self,
        x1: int,
        y1: int,
        x2: int,
        y2: int
    ) -> None:
        """Remove the shared wall between adjacent cells."""
        if not (
            0 <= x1 < self.width
            and 0 <= y1 < self.height
            and (x2, y2) in self.get_neighbors(x1, y1)
        ):
            raise ValueError("Cells must be valid and adjacent")

        dx = x2 - x1
        dy = y2 - y1

        walls = {
            (0, -1): (1, 4),
            (1, 0): (2, 8),
            (0, 1): (4, 1),
            (-1, 0): (8, 2)
        }

        wall1, wall2 = walls[(dx, dy)]

        self.grid[y1][x1] &= ~wall1
        self.grid[y2][x2] &= ~wall2

    def generate(self, seed: int | None = None) -> None:
        rng = random.Random(seed)

        self.grid = [
            [15 for _ in range(self.width)]
            for _ in range(self.height)
        ]

        self.pattern_cells = create_pattern(
            self.width,
            self.height
        )

        start = (0, 0)
        stack = [start]
        visited = {start}

        while stack:
            x, y = stack[-1]

            neighbors = [
                (nx, ny)
                for nx, ny in self.get_neighbors(x, y)
                if (nx, ny) not in visited
                and (nx, ny) not in self.pattern_cells
            ]

            if neighbors:
                nx, ny = rng.choice(neighbors)
                self.remove_wall(x, y, nx, ny)

                visited.add((nx, ny))
                stack.append((nx, ny))
            else:
                stack.pop()
