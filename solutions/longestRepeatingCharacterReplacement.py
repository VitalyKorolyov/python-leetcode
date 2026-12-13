# 424. Longest Repeating Character Replacement - https://leetcode.com/problems/longest-repeating-character-replacement/description/F


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxFreq = maxLength = 0
        left = right = 0
        freq = {}

        while right < len(s):
            ch = s[right]

            freq[ch] = freq.get(ch, 0) + 1
            maxFreq = max(maxFreq, freq[ch])

            if (right - left + 1) - maxFreq > k:
                freq[s[left]] -= 1
                left += 1

            maxLength = max(maxLength, right - left + 1)
            right += 1

        return maxLength
