def find(grid: list[list[int]], x: int, y: int) -> dict[tuple[int, int], str]:
    pos: dict[tuple[int, int], str] = {}
    cell = grid[y][x]
    if (cell & 1) == 0:
        pos[(x, y - 1)] = 'N'
    if (cell & 2) == 0:
        pos[(x + 1, y)] = 'E'
    if (cell & 4) == 0:
        pos[(x, y + 1)] = 'S'
    if (cell & 8) == 0:
        pos[(x - 1, y)] = 'W'
    return pos


def seek(grid: list[list[int]],start: tuple[int, int], end: tuple[int, int]) -> str:
    queue = [start]
    path: dict[tuple[int, int], str] = {start: ''}
    check = []
    while queue:
        x, y = queue.pop(0)
        if (x, y) in check:
            continue
        check += [(x, y)]
        if (x, y) == end:
            break
        for cell, letter in find(grid, x, y).items():
            if cell not in path:
                path[cell] = path[(x, y)] + letter
                queue += [cell]
    return path[end]


def trace(start: tuple[int, int], path: str) -> list[tuple[int, int]]:
    x, y = start
    cells = [start]
    for letter in path:
        if letter == 'N':
            y -= 1
        elif letter == 'E':
            x += 1
        elif letter == 'S':
            y += 1
        elif letter == 'W':
            x -= 1
        cells += [(x, y)]
    return cells
