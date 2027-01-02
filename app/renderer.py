MAGENTA = "\033[35m"
RESET = "\033[0m"


def render_maze(
    grid: list[list[int]],
    entry: tuple[int, int],
    exit_pos: tuple[int, int],
    pattern_cells: set[tuple[int, int]],
    path_cells: list[tuple[int, int]],
) -> None:
    """Display the maze using terminal block characters."""
    height = len(grid)
    width = len(grid[0])

    canvas = [
        ["██" for _ in range(width * 2 + 1)]
        for _ in range(height * 2 + 1)
    ]

    for y in range(height):
        for x in range(width):
            cx = x * 2 + 1
            cy = y * 2 + 1

            if (x, y) in pattern_cells:
                canvas[cy][cx] = "▓▓"
                continue

            if (x, y) == entry:
                canvas[cy][cx] = "E "
            elif (x, y) == exit_pos:
                canvas[cy][cx] = "X "
            elif (x, y) in path_cells:
                canvas[cy][cx] = MAGENTA + "▓▓" + RESET
            else:
                canvas[cy][cx] = "  "

            cell = grid[y][x]

            if not (cell & 1):
                canvas[cy - 1][cx] = "  "

            if not (cell & 2):
                canvas[cy][cx + 1] = "  "

            if not (cell & 4):
                canvas[cy + 1][cx] = "  "

            if not (cell & 8):
                canvas[cy][cx - 1] = "  "

    for i in range(len(path_cells) -1):
        x1, y1 = path_cells[i]
        x2, y2 = path_cells[i + 1]
        canvas[y1 + y2 + 1][x1 + x2 + 1] = MAGENTA + "▓▓" + RESET

    for row in canvas:
        print("".join(row))
