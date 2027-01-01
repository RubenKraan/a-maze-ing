def validate_walls(grid: list[list[int]]) -> bool:
    """Check that neighboring walls are consistent."""
    height = len(grid)

    if height == 0:
        return False

    width = len(grid[0])

    if width == 0:
        return False

    if any(len(row) != width for row in grid):
        return False

    for y in range(height):
        for x in range(width):
            cell = grid[y][x]

            if not 0 <= cell <= 15:
                return False

            if x < width - 1:
                east = bool(cell & 2)
                west = bool(grid[y][x + 1] & 8)

                if east != west:
                    return False

            if y < height - 1:
                south = bool(cell & 4)
                north = bool(grid[y + 1][x] & 1)

                if south != north:
                    return False

    return True


def validate_boundaries(grid: list[list[int]]) -> bool:
    """Check that every external wall is closed."""
    if not grid or not grid[0]:
        return False

    height = len(grid)
    width = len(grid[0])

    if any(len(row) != width for row in grid):
        return False

    for x in range(width):
        if not (grid[0][x] & 1):
            return False

        if not (grid[height - 1][x] & 4):
            return False

    for y in range(height):
        if not (grid[y][0] & 8):
            return False

        if not (grid[y][width - 1] & 2):
            return False

    return True


def is_connected(
    grid: list[list[int]],
    pattern_cells: set[tuple[int, int]] | None = None,
) -> bool:
    if pattern_cells is None:
        pattern_cells = set()

    if not validate_walls(grid):
        return False

    if not validate_boundaries(grid):
        return False

    height = len(grid)
    width = len(grid[0])

    directions = [
        (0, -1, 1),
        (1, 0, 2),
        (0, 1, 4),
        (-1, 0, 8),
    ]

    visited = {(0, 0)}
    stack = [(0, 0)]

    while stack:
        x, y = stack.pop()

        for dx, dy, wall in directions:
            nx = x + dx
            ny = y + dy

            if not (0 <= nx < width and 0 <= ny < height):
                continue

            if (nx, ny) in pattern_cells:
                continue

            if grid[y][x] & wall:
                continue

            if (nx, ny) not in visited:
                visited.add((nx, ny))
                stack.append((nx, ny))

    return len(visited) == (
        width * height - len(pattern_cells)
    )


def is_perfect(
    grid: list[list[int]],
    pattern_cells: set[tuple[int, int]] | None = None,
) -> bool:
    if pattern_cells is None:
        pattern_cells = set()

    if not is_connected(grid, pattern_cells):
        return False

    height = len(grid)
    width = len(grid[0])

    usable_cells = width * height - len(pattern_cells)
    passages = 0

    for y in range(height):
        for x in range(width):
            if (x, y) in pattern_cells:
                continue

            cell = grid[y][x]

            if x < width - 1:
                if (x + 1, y) not in pattern_cells:
                    if not (cell & 2):
                        passages += 1

            if y < height - 1:
                if (x, y + 1) not in pattern_cells:
                    if not (cell & 4):
                        passages += 1

    return passages == usable_cells - 1
