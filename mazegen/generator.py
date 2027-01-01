class MazeGenerator:
    def __init__(self, width: int, height: int) -> None:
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
