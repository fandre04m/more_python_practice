#!/usr/bin/env python3

# Write a function that maps a constellation of stars onto a grid
# and returns the visual representation as a list of strings.
#
# The function should:
# - Take a list of star coordinates as tuples (row, col)
#       and grid size as integer
# - Return a list of strings representing the grid
# - Stars are represented by '*' and empty spaces by '.'
# - Grid coordinates start from (0, 0) at top-left
# - Ignore coordinates outside the grid boundaries
# - Handle duplicate coordinates (star appears only once)
#
# Signature:
#   def constellation_mapper(stars: list[tuple[int, int]], dim: int
#       ) -> list[str]:
#
# Examples:
#   constellation_mapper([(0, 0), (1, 1), (2, 2)], 3)
#   Expected: ['*..', '.*.', '..*']
#
#   constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3)
#   Expected: ['.*.', '***', '.*.']
#
#   constellation_mapper([], 2))
#   Expected: ['..', '..']
#
#   constellation_mapper([(0, 0), (0, 0), (1, 1)], 2)
#   Expected: ['*.', '.*']
#
#   constellation_mapper([(0, 0), (5, 5)], 3)
#   Expected: ['*..', '...', '...']
#
#   constellation_mapper([(1, 0), (1, 1), (1, 2)], 3)
#   Expected: ['...', '***', '...']


def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    result: list[str] = []

    for row in range(dim):
        line: str = ""
        for col in range(dim):
            if (row, col) in stars:
                line += "*"
            else:
                line += "."
        result.append(line)
    return result


def main() -> None:
    constellation: list = [(0, 0), (5, 1)]
    dimension: int = 3

    print(f"Constellation: {constellation} Size: {dimension}\n"
          f"{constellation_mapper(constellation, dimension)}")


if __name__ == "__main__":
    main()
