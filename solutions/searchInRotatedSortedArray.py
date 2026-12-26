# 33. Search in Rotated Sorted Array - https://leetcode.com/problems/search-in-rotated-sorted-array/description/


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (right - left) // 2 + left

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[right] >= target > nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1

        return left if nums and nums[left] == target else -1
