class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # key:value nr:index

        for i, nr in enumerate(nums):
            if target-nr in seen:
                return [seen[target-nr], i]
            seen[nr] = i
