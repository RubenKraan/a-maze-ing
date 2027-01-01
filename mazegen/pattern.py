PATTERN_42 = (
    "#...#.#####",
    "#...#.....#",
    "#####.#####",
    "....#.#....",
    "....#.#####",
)


def create_pattern(
    width: int,
    height: int,
) -> set[tuple[int, int]]:
    """Return coordinates of closed cells forming 42."""
    pattern_height = len(PATTERN_42)
    pattern_width = len(PATTERN_42[0])

    if width < pattern_width + 2:
        return set()

    if height < pattern_height + 2:
        return set()

    offset_x = (width - pattern_width) // 2
    offset_y = (height - pattern_height) // 2

    cells: set[tuple[int, int]] = set()

    for y, row in enumerate(PATTERN_42):
        for x, character in enumerate(row):
            if character == "#":
                cells.add((offset_x + x, offset_y + y))

    return cells
