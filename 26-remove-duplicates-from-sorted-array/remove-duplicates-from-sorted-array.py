class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        j = 0
        
        freq_map = {}
        for i in range(n):
            freq_map[nums[i]] = 0
        for k in freq_map:
            nums[j] = k
            j += 1
        return j