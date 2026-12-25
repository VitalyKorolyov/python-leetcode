import pytest

from solutions.findFirstAndLastPositionOfElementInSortedArray import Solution


@pytest.mark.parametrize(
    ("nums", "target", "expected"),
    [
        ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
        ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
        ([], 0, [-1, -1]),
        ([4], 4, [0, 0]),
        ([4], 2, [-1, -1]),
        ([2, 2, 2, 2, 2], 2, [0, 4]),
        ([1, 2, 2, 2, 3], 2, [1, 3]),
        ([2, 2, 3, 4], 2, [0, 1]),
        ([1, 2, 3, 3], 3, [2, 3]),
    ],
)
def test_search_range_returns_first_and_last_matching_indices(nums, target, expected):
    assert Solution().searchRange(nums, target) == expected
