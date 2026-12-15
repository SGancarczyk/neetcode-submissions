class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}

        for nr in nums:
            frequency[nr] = frequency.get(nr, 0) + 1
        return [x[0] for x in sorted(frequency.items(), key= lambda x: x[1], reverse=True)[:k]]
            