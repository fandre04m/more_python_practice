#!/usr/bin/env python3

# Write a function that finds the intersection of multiple sorted lists.
# Return a new list containing elements that appear
# in ALL input lists, in sorted order.
#
# The function should:
# - Return elements that appear in ALL lists
# - Result should be sorted in ascending order
# - Remove duplicates from the result
# - Handle empty input or empty lists gracefully
# - If any list is empty, the intersection is empty
#
# Signature:
#   def list_intersection_finder(lists: list[list[int]]) -> list[int]:
#
#   list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]])
#   Expected: [2, 3]
#
#   list_intersection_finder([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]])
#   Expected: [4]
#
#   list_intersection_finder([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]])
#   Expected: [1, 2, 3]
#
#   list_intersection_finder([[1, 2, 3], [4, 5, 6]])
#   Expected: []
#
#   list_intersection_finder([])
#   Expected: []
#
#   list_intersection_finder([[1, 2, 3], []]))
#   Expected: []
#
#   list_intersection_finder([[5]])
#   Expected: [5]


def list_intersection_finder_comp(lists: list[list[int]]) -> list[int]:
    if not lists:
        return []

    control: list[int] = lists[0]
    inter: list[int] = [
        num for num in control
        if all(num in sublist for sublist in lists[1:])
    ]

    return sorted(set(inter))


def list_intersection_finder_set(lists: list[list[int]]) -> list[int]:
    if not lists:
        return []

    control: set[int] = set(lists[0])
    for sublist in lists[1:]:
        control.intersection_update(sublist)
        if not control:
            return []

    return sorted(control)


def main() -> None:
    lists: list[list[int]] = [[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]]

    print(f"Comprehension:\nList: {lists}\nResult: "
          f"{list_intersection_finder_comp(lists)}")
    print()
    print(f"Set operations:\nList: {lists}\nResult: "
          f"{list_intersection_finder_set(lists)}")


if __name__ == "__main__":
    main()
