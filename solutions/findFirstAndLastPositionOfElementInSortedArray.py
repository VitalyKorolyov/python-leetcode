# 34. Find First and Last Position of Element in Sorted Array - https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/description/
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        lowerBound = self.lowerBoundSearch(nums, target)
        upperBound = self.upperBoundSearch(nums, target)

        return [lowerBound, upperBound]

    def lowerBoundSearch(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid

        return left if nums and nums[left] == target else -1

    def upperBoundSearch(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2 + 1

            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                left = mid

        return right if nums and nums[right] == target else -1
