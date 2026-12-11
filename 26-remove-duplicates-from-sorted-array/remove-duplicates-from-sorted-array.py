class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # if not nums:
        #     return 0
            
        # i = 1
        # k = 1
        # n = len(nums)

        # while(i < n):
        #     if nums[i] != nums[i - 1]:
        #         nums[k] = nums[i]
        #         k += 1
        #     i += 1
        # return k

        n = len(nums)
        j = 0
        
        freq_map = {}
        for i in range(n):
            freq_map[nums[i]] = 0
        for k in freq_map:
            nums[j] = k
            j += 1
        return j