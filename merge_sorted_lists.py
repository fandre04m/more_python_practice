#!/usr/bin/env python3
# Write a function that merges multiple sorted lists
# into one sorted list while maintaining the sort order efficiently.
#
# The function should:
# - Take a list of sorted integer lists as input
# - Return a single merged list in ascending order
# - Preserve all duplicate elements in the final result
# - Handle empty lists and empty input gracefully
# - Maintain optimal efficiency for large inputs
#
# Rules:
# - All input lists are guaranteed to be sorted in ascending order
# - Empty lists should be ignored during merging
# - Return empty list if no valid input is provided
# - Preserve duplicates across different lists
# - Handle negative numbers correctly
#
# Edge cases to handle:
# - Empty input list: return empty list
# - Lists containing only empty lists: return empty list
# - Single list input: return copy of that list
# - All duplicate elements: preserve all instances
# - Negative numbers: handle correctly in sort order
#
# Signature:
#   def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
#
# Examples:
# Input
#   merge_sorted_lists([[1, 3, 5], [2, 4, 6]])
# Output
#   [1, 2, 3, 4, 5, 6]
#
# Input
#   merge_sorted_lists([[1, 5, 9], [2, 3, 8], [4, 6, 7]])
# Output
#   [1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# Input
#   merge_sorted_lists([[5], [1, 3], [2, 4]])
# Output
#   [1, 2, 3, 4, 5]
#
# Input
#   merge_sorted_lists([[1, 1, 2], [2, 3, 3]])
# Output
#   [1, 1, 2, 2, 3, 3]
#
# Input
#   merge_sorted_lists([[], [1, 2, 3]])
# Output
#   [1, 2, 3]
#
# Input
#   merge_sorted_lists([[]])
# Output
#   []
#
# Input
#   merge_sorted_lists([[-5, -1, 0], [-3, 2, 4]])
# Output
#   [-5, -3, -1, 0, 2, 4]
#
# Input
#   merge_sorted_lists([[10], [10], [10]])
# Output
#   [10, 10, 10]

def merge_sorted_lists_iter(lists: list[list[int]]) -> list[int]:
    if not lists:
        return []

    big_list: list[int] = lists[0].copy()
    for sublist in lists[1:]:
        temp: list[int] = []
        i: int = 0
        j: int = 0
        while i < len(big_list) and j < len(sublist):
            if big_list[i] <= sublist[j]:
                temp.append(big_list[i])
                i += 1
            else:
                temp.append(sublist[j])
                j += 1

        temp.extend(big_list[i:])
        temp.extend(sublist[j:])
        big_list = temp

    return big_list


def merge_sorted_lists_div(lists: list[list[int]]) -> list[int]:
    if not lists:
        return []

    while len(lists) > 1:
        temp: list[list[int]] = []

        for i in range(0, len(lists), 2):
            if i + 1 < len(lists):
                temp.append(merge_sorted_lists_iter(lists[i:i + 2]))
            else:
                temp.append(lists[i])

        lists = temp

    return lists[0]


def main() -> None:
    lists: list[list[int]] = [[1, 5, 9], [2, 3, 8], [4, 6, 7]]

    print("Iteration method:")
    print(f"Lists: {lists}\nResult: {merge_sorted_lists_iter(lists)}")
    print()
    print("Divide and conquer method:")
    print(f"Lists: {lists}\nResult: {merge_sorted_lists_div(lists)}")


if __name__ == "__main__":
    main()
