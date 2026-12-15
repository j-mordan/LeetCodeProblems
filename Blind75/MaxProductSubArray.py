class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_p = nums[0]
        curr_max = 1
        curr_min = 1
        for n in nums:
            curr_max *= n
            curr_min *= n
            temp = curr_max
            curr_max = max(curr_max, curr_min, n)
            curr_min = min(temp, curr_min, n)
            max_p = max(curr_max, curr_min, max_p)
        return max_p

#notes: not the most eloquent solution, but functions. Make sure to take advantage of max and min functions in the future.
#mastery of concept: 6/10