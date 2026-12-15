class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, num in enumerate(nums):
            for x in range(i+1, len(nums)):
                if nums[x] == target - num:
                    return [i, x]
