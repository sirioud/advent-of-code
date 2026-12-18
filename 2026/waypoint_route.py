import os

BASE_DIR: str = os.path.dirname(os.path.abspath(__file__))
FILE_PATH: str = os.path.join(BASE_DIR, "input2-route.txt")

CYCLE: str = "roygbv"


def read_program(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read().strip()


def steps_to_next(position: int, target: str) -> int:
    steps: int = 0
    next_position: int = position

    while True:
        next_position = (next_position + 1) % len(CYCLE)
        steps += 1
        if CYCLE[next_position] == target:
            break

    return steps


def total_distance(program: str) -> int:
    position: int = 0
    distance: int = 0

    for target in program:
        steps: int = steps_to_next(position, target)
        distance += steps
        position = CYCLE.index(target)

    return distance


def count_colors(program: str) -> dict[str, int]:
    counts: dict[str, int] = {}

    for color in CYCLE:
        counts[color] = 0

    for ch in program:
        counts[ch] += 1

    return counts


def rearranged_distance(program: str) -> int:
    counts: dict[str, int] = count_colors(program)
    position: int = 0
    distance: int = 0
    remaining: int = len(program)

    while remaining > 0:
        best_color: str = ""
        best_steps: int = -1

        for color in CYCLE:
            if counts[color] <= 0:
                continue

            steps: int = steps_to_next(position, color)
            if steps > best_steps:
                best_steps = steps
                best_color = color

        distance += best_steps
        counts[best_color] -= 1
        position = CYCLE.index(best_color)
        remaining -= 1

    return distance


def main() -> None:
    program: str = read_program(FILE_PATH)

    part_one_result: int = total_distance(program)
    print(f"Part One - Total distance traveled: {part_one_result}")

    part_two_result: int = rearranged_distance(program)
    print(f"Part Two - Total distance traveled: {part_two_result}")


if __name__ == "__main__":
    main()
