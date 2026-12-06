# 3. Longest Substring Without Repeating Characters - https://leetcode.com/problems/longest-substring-without-repeating-characters/description/
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lastSeen = {}
        length, left = 0, 0

        for right in range(len(s)):
            current = s[right]
            if current in lastSeen:
                left = max(left, lastSeen[current] + 1)

            length = max(right - left + 1, length)
            lastSeen[current] = right

        return length
