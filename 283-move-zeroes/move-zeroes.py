class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if n == 1:
            return

        insert_pos = 0
        for i in range(n):
            if nums[i] != 0:
                nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
                insert_pos += 1
    
    # ------------------------------------------------
    #                      OR
    # ------------------------------------------------
        # n = len(nums)
        # insert_pos = n - 1
        # i = 0
        
        # while i < insert_pos:
        #     if nums[i] == 0:
        #         for j in range(i, insert_pos):
        #             nums[j] = nums[j + 1]
        #         nums[insert_pos] = 0
        #         insert_pos -= 1
        #     else:
        #         i += 1