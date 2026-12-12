import pytest

from solutions.sortAnArray import Solution


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([], []),
        ([5], [5]),
        ([5, 2, 3, 1], [1, 2, 3, 5]),
        ([5, 1, 1, 2, 0, 0], [0, 0, 1, 1, 2, 5]),
        ([-2, 3, -5, 0, 2, -1], [-5, -2, -1, 0, 2, 3]),
    ],
)
def test_sort_array_returns_values_in_ascending_order(nums, expected):
    assert Solution().sortArray(nums) == expected
