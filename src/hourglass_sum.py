from typing import List

import pytest


def hourglass_sum(arr: List[List[int]]) -> int:
    max_total: int = (-9 * 7) + 1  # Es la cantidad minima que puede haber
    suma_total: int = 0
    for i in range(4):
        for j in range(4):
            top: int = arr[i][j] + arr[i][j + 1] + arr[i][j + 2]
            mid: int = arr[i + 1][j + 1]
            down: int = arr[i + 2][j] + arr[i + 2][j + 1] + arr[i + 2][j + 2]

            suma_total = top + mid + down

            if suma_total > max_total:
                max_total = suma_total

    return max_total


@pytest.mark.parametrize(
    "arr, expected",
    [
        (
            [
                [1, 1, 1, 0, 0, 0],
                [0, 1, 0, 0, 0, 0],
                [1, 1, 1, 0, 0, 0],
                [0, 0, 2, 4, 4, 0],
                [0, 0, 0, 2, 0, 0],
                [0, 0, 1, 2, 4, 0],
            ],
            19,
        )
    ],
)
def test_hourglass_sum(arr: List[List[int]], expected: int):
    assert hourglass_sum(arr) == expected
