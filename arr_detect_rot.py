#!/usr/bin/env python3

# Write a Python function that takes two lists (arrays) as parameters and
# determines if the second list is a rotation
# of the first list (left or right).
#
# A rotation means that the elements are shifted circularly.
# For example, shifting [1, 2, 3] to the right by one position
# results in [3, 1, 2].
#
# The function must return True if arr2 is a rotation of arr1,
# and False otherwise. If the arrays have different lengths,
# they cannot be rotations of each other.
# Two empty arrays are considered rotations of each other.
#
# Signature:
#   def array_rotation_detector(arr1: list, arr2: list) -> bool:
#
# Examples:
#   array_rotation_detector([1, 2, 3, 4, 5], [4, 5, 1, 2, 3])
#   Expected: True
#
#   array_rotation_detector([1, 2, 3, 4, 5], [5, 1, 2, 3, 4])
#   Expected: True
#
#   array_rotation_detector([1, 2, 3], [3, 2, 1])
#   Expected: False
#
#   array_rotation_detector([1, 2], [1, 2, 3])
#   Expected: False
#
#   array_rotation_detector([], [])
#   Expected: True


def array_rotation_detector_slice(arr1: list, arr2: list) -> bool:
    if len(arr1) != len(arr2):
        return False
    if len(arr1) == 0:
        return True
    for i in range(len(arr1)):
        if arr1[i:] + arr1[:i] == arr2:
            return True

    return False


def array_rotation_detector_concat(arr1: list, arr2: list) -> bool:
    if len(arr1) != len(arr2):
        return False
    if len(arr1) == 0:
        return True
    big_arr: list = arr1 + arr1
    for i in range(len(arr1)):
        if big_arr[i:i + len(arr1)] == arr2:
            return True

    return False


def array_rotation_detector_ite_rot(arr1: list, arr2: list) -> bool:
    if len(arr1) != len(arr2):
        return False
    if len(arr1) == 0:
        return True
    temp = arr1.copy()
    for _ in range(len(arr1)):
        temp.append(temp.pop(0))
        if temp == arr2:
            return True

    return False


def main() -> None:
    arr1: list = [1, 2, 3]
    arr2: list = [3, 1, 2]

    print(f"Slicing method: {array_rotation_detector_slice(arr1, arr2)}")
    print(f"Concatenate method: {array_rotation_detector_concat(arr1, arr2)}")
    print(f"Iterate method: {array_rotation_detector_ite_rot(arr1, arr2)}")


if __name__ == "__main__":
    main()
