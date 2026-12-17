class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            curr = (left + right) // 2
            if nums[curr] == target:
                return curr
            elif nums[left] <= nums[curr]:
                if nums[left] <= target < nums[curr]:
                    right = curr - 1
                else:
                    left = curr + 1
            else:
                if nums[right] >= target > nums[curr]:
                    left = curr + 1
                else:
                    right = curr - 1
        return -1

#notes: practice binary search, especially when to use < or <=. Also, I just found out that you can use x <= y <= z in Python, which is cool.
#mastery of concept: 6/10