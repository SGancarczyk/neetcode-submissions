class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums = sorted(set(nums))
        print(nums)
        i = 0
        max_counter = 1
        counter = 1
        
        while i<len(nums)-1:
            if abs(nums[i] - nums[i+1]) != 1:
                counter = 1
            else:
                counter += 1
                if counter > max_counter:
                    max_counter = counter
            i+=1
        
        return max_counter