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
