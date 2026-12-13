class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        freq = {}
        
        for i in range(0, n):
            remaning = target - nums[i]
            if remaning in freq:
                return [freq[remaning], i]
            freq[nums[i]] = i

    # -----------------------------------------------------------
    #                               OR
    # -----------------------------------------------------------

        # n = len(nums)
    
        # if n == 2:
        #     return [0, 1]
        
        # for i in range(0, n - 1):
        #     for j in range(i + 1, n):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]