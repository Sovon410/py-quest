class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first = second = third = float("-inf")

        for num in nums:
            if num in (first, second, third):
                continue

            if num > first:
                first, second, third = num, first, second
            elif num > second:
                second, third = num, second
            elif num > third:
                third = num

        return first if third == float("-inf") else third
    
    # --------------------------------------------------------------------
    #                                   OR
    # --------------------------------------------------------------------

        # first_max = second_max = third_max = float("-inf")

        # for num in nums:
        #     if num > first_max:
        #         first_max = num
        
        # for num in nums:
        #     if first_max > num > second_max:
        #         second_max = num
        
        # for num in nums:
        #     if second_max > num > third_max:
        #         third_max = num
        # return first_max if third_max == float("-inf") else third_max