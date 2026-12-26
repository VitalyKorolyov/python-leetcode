import pytest

from solutions.searchInRotatedSortedArray import Solution


@pytest.mark.parametrize(
    ("nums", "target", "expected"),
    [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([1], 0, -1),
        ([1], 1, 0),
        ([], 5, -1),
        ([1, 2, 3, 4, 5, 6, 7], 1, 0),
        ([1, 2, 3, 4, 5, 6, 7], 7, 6),
        ([6, 7, 1, 2, 3, 4, 5], 6, 0),
        ([6, 7, 1, 2, 3, 4, 5], 5, 6),
        ([6, 7, 1, 2, 3, 4, 5], 1, 2),
        ([6, 7, 1, 2, 3, 4, 5], 4, 5),
        ([3, 4, 5, 6, 7, 1, 2], 0, -1),
        ([3, 4, 5, 6, 7, 1, 2], 8, -1),
        ([2, 1], 1, 1),
        ([2, 1], 2, 0),
    ],
)
def test_search_returns_target_index_or_minus_one(nums, target, expected):
    assert Solution().search(nums, target) == expected
