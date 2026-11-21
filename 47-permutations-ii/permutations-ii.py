class Solution:
    def get_permu(self, nums: List[int], idx: int, result: List[List[int]]):
        if idx == len(nums):
            result.append(nums.copy())
            return
        
        used = set()
        for i in range(idx, len(nums)):
            if nums[i] in used:
                continue
            used.add(nums[i])
            
            nums[idx], nums[i] = nums[i], nums[idx]
            self.get_permu(nums, idx + 1, result)

            nums[idx], nums[i] = nums[i], nums[idx]


    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        result = []
        self.get_permu(nums, 0, result)

        return result