class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        num_range = set([i for i in range(len(nums) + 1)])
        missing_ele = num_range.difference(set(nums))
        return missing_ele.pop()