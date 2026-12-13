import pytest

from solutions.longestRepeatingCharacterReplacement import Solution


@pytest.mark.parametrize(
    ("s", "k", "expected"),
    [
        ("", 0, 0),
        ("A", 0, 1),
        ("AAAA", 0, 4),
        ("ABAB", 2, 4),
        ("AABABBA", 1, 4),
        ("ABBB", 2, 4),
        ("ABCD", 1, 2),
        ("ABC", 5, 3),
    ],
)
def test_character_replacement_returns_longest_valid_substring(s, k, expected):
    assert Solution().characterReplacement(s, k) == expected
