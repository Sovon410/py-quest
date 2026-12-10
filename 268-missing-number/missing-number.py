class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # num_range = set([i for i in range(len(nums) + 1)])
        # missing_ele = num_range.difference(set(nums))
        # return missing_ele.pop()

        # OR

        n = len(nums)
        expected_sum = n * (n + 1) // 2
        return expected_sum - sum(nums)