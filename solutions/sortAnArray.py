# 912. Sort an Array - https://leetcode.com/problems/sort-an-array/description/


class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        return self.mergeSort(nums, 0, len(nums) - 1)

    def mergeSort(self, nums: list[int], left: int, right: int) -> list[int]:
        if left > right:
            return []

        if left == right:
            return [nums[left]]

        mid = (right - left) // 2 + left

        leftSub = self.mergeSort(nums, left, mid)
        rightSub = self.mergeSort(nums, mid + 1, right)

        return self.merge(leftSub, rightSub)

    def merge(self, left: list[int], right: list[int]) -> list[int]:
        result = []

        leftIndex, rightIndex = 0, 0

        while leftIndex < len(left) and rightIndex < len(right):
            if left[leftIndex] <= right[rightIndex]:
                result.append(left[leftIndex])
                leftIndex += 1
            else:
                result.append(right[rightIndex])
                rightIndex += 1

        if leftIndex < len(left):
            result += left[leftIndex:]

        if rightIndex < len(right):
            result += right[rightIndex:]

        return result
