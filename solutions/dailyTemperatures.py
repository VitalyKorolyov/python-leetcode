# 739. Daily Temperatures - https://leetcode.com/problems/daily-temperatures/description/
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answer = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures) - 1, -1, -1):
            while stack and temperatures[i] > stack[-1][1]:
                stack.pop()

            answer[i] = stack[-1][0] - i if stack else answer[i]
            stack.append((i, temperatures[i]))

        return answer
