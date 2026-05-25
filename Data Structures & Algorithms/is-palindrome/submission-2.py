import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        data = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        
        index = len(list(data)) - 1

        for i, c in enumerate(data):
            if c != data[index]:
                return False
            index -= 1

        return True