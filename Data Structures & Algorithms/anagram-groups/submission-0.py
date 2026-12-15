class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        for i in strs:
            sorted_string = str(sorted(i))
            if sorted_string in anagrams:
                anagrams[sorted_string].append(i)
            else:
                anagrams[sorted_string] = [i]

        return list(anagrams.values())

            