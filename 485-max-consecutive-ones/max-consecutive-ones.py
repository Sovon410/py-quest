class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0
        max_count = 0
        
        for i in range(0, n):
            if nums[i] == 1:
                count += 1
                if count > max_count:
                    max_count = count
            elif nums[i] == 0:
                count = 0
        
        return max_count
        
        return max_count