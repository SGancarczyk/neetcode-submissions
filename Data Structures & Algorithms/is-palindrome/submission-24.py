class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        so when i got word that has even number lets say six

        abccba

        then i indexes 0, 1, and 2 with 3, 4, 5 ( in range (6) and i check s[i] != s[-1-i])
        
        """
        s = s.lower()
        t = ""
        for i in s:
            if 96<ord(i)<122 or 47<ord(i)<58:
                t += i

        for i in range(len(t)//2):
            left = t[i]
            right = t[-1-i]
            print(left, right)
            if left != right:
                return False
        return True