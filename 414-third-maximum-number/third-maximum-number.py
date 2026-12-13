class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first_max = second_max = third_max = float("-inf")

        for num in nums:
            if num > first_max:
                first_max = num
        
        for num in nums:
            if first_max > num > second_max:
                second_max = num
        
        for num in nums:
            if second_max > num > third_max:
                third_max = num
        return first_max if third_max == float("-inf") else third_max