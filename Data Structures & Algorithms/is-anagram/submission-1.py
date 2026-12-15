class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        unique_s = set(s)
        unique_t = set(t)

        if unique_s != unique_t:
            return False

        for char in unique_s:
            if s.count(char) != t.count(char):
                return False

        return True