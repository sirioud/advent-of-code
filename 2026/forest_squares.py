import os

BASE_DIR: str = os.path.dirname(os.path.abspath(__file__))
FILE_PATH: str = os.path.join(BASE_DIR, "input3-forest.txt")


def read_grid(file_path: str) -> list[str]:
    grid: list[str] = []

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line:
                grid.append(line)

    return grid


def count_squares(grid: list[str]) -> int:
    row_count: int = len(grid)
    column_count: int = len(grid[0])
    square_count: int = 0

    for row_one in range(row_count):
        for row_two in range(row_one + 1, row_count):
            side_length: int = row_two - row_one
            common_columns: list[int] = []

            for column in range(column_count):
                if grid[row_one][column] == "#" and grid[row_two][column] == "#":
                    common_columns.append(column)

            common_column_set: set[int] = set(common_columns)

            for column_one in common_columns:
                column_two: int = column_one + side_length
                if column_two in common_column_set:
                    square_count += 1

    return square_count


def find_trees(grid: list[str]) -> set[tuple[int, int]]:
    trees: set[tuple[int, int]] = set()

    for row in range(len(grid)):
        for column in range(len(grid[row])):
            if grid[row][column] == "#":
                trees.add((row, column))

    return trees


def count_all_squares(grid: list[str]) -> int:
    trees: set[tuple[int, int]] = find_trees(grid)
    tree_list: list[tuple[int, int]] = list(trees)
    side_matches: int = 0

    for first in range(len(tree_list)):
        for second in range(first + 1, len(tree_list)):
            point_a: tuple[int, int] = tree_list[first]
            point_b: tuple[int, int] = tree_list[second]
            delta_row: int = point_b[0] - point_a[0]
            delta_column: int = point_b[1] - point_a[1]

            for perpendicular in [(-delta_column, delta_row), (delta_column, -delta_row)]:
                point_c: tuple[int, int] = (
                    point_b[0] + perpendicular[0],
                    point_b[1] + perpendicular[1],
                )
                point_d: tuple[int, int] = (
                    point_a[0] + perpendicular[0],
                    point_a[1] + perpendicular[1],
                )

                if point_c in trees and point_d in trees:
                    side_matches += 1

    return side_matches // 4


def main() -> None:
    grid: list[str] = read_grid(FILE_PATH)

    part_one_result: int = count_squares(grid)
    print(f"Part One - Total squares found: {part_one_result}")

    part_two_result: int = count_all_squares(grid)
    print(f"Part Two - Total squares found (including rotated): {part_two_result}")


if __name__ == "__main__":
    main()
