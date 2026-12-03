class Solution:
    def helper(
        self,
        arr: list[int],
        idx: int,
        target: int,
        ans: set[tuple[int, ...]],
        combin: list[int]
    ):
        if target == 0:
            ans.add(tuple(combin))
            return
        if idx == len(arr) or target < 0:
            return
        
        # Include arr[idx] (stay at idx to allow reusing the same element)
        combin.append(arr[idx])
        self.helper(arr, idx, target - arr[idx], ans, combin)
        
        # Backtrack and exclude arr[idx]
        combin.pop()
        self.helper(arr, idx + 1, target, ans, combin)

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = set()
        self.helper(candidates, 0, target, ans, [])
        return [list(c) for c in ans]