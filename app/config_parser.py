from dataclasses import dataclass


@dataclass
class MazeConfig:
    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    seed: int | None = None


def parse_coordinates(value: str) -> tuple[int, int]:
    parts = value.split(",")

    if len(parts) != 2:
        raise ValueError("Coordinates must use x,y format")

    return int(parts[0].strip()), int(parts[1].strip())


def parse_config(filename: str) -> MazeConfig:
    values: dict[str, str] = {}

    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                raise ValueError(
                    f"Line {line_number}: expected KEY=VALUE"
                )

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()

            if not key or not value:
                raise ValueError(
                    f"Line {line_number}: empty key or value"
                )

            if key in values:
                raise ValueError(
                    f"Line {line_number}: duplicate key '{key}'"
                )

            values[key] = value

    required = {
        "WIDTH", "HEIGHT", "ENTRY",
        "EXIT", "OUTPUT_FILE", "PERFECT"
    }

    missing = required - values.keys()

    if missing:
        raise ValueError(
            f"Missing required keys: {', '.join(missing)}"
        )

    allowed = required | {"SEED"}
    unknown = values.keys() - allowed

    if unknown:
        raise ValueError(
            f"Unknown keys: {', '.join(unknown)}"
        )

    try:
        width = int(values["WIDTH"])
        height = int(values["HEIGHT"])
        entry = parse_coordinates(values["ENTRY"])
        exit = parse_coordinates(values["EXIT"])
        output_file = values["OUTPUT_FILE"]
        perfect = values["PERFECT"].lower() in ("true", "1", "yes")
        seed = int(values["SEED"]) if "SEED" in values else None
    except ValueError as e:
        raise ValueError(f"Invalid value: {e}")

    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive integers")

    if width * height < 2:
        raise ValueError("Maze must have at least 2 cells")

    for name, (x, y) in (("ENTRY", entry), ("EXIT", exit)):
        if not (0 <= x < width) or not (0 <= y < height):
            raise ValueError(
                f"{name} coordinates {x},{y} are out of bounds for maze size"
                "{width}x{height}"
            )

    if entry == exit:
        raise ValueError("Entry and exit positions cannot be the same")

    return MazeConfig(
        width=width,
        height=height,
        entry=entry,
        exit=exit,
        output_file=output_file,
        perfect=perfect,
        seed=seed
    )
