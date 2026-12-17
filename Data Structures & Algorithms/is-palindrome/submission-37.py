class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        this is two pointer question i suppose


        the only challange is cleaning data

        then just use left pointer and right pointer, and while loop as long as left < right

        """

        s = s.strip().lower()
        text = ""
        for char in s:
            if char.isnumeric():
                text += char
            elif 96 < ord(char) < 123:
                text += char
        
        left = 0
        right = len(text) - 1

        while left < right:
            print(text[left], text[right])
            if text[left] != text[right]:
                return False
            left += 1
            right -= 1
        return True
