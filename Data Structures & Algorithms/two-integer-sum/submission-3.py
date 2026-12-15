class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, nr in enumerate(nums):
            if target-nr in nums[i+1:]:
                return [i, nums[i+1:].index(target-nr) + i + 1]