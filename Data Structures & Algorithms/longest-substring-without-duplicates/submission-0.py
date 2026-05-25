class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        temp = set()
        l = 0
        output = 0

        for i in range(len(s)):
            
            while s[i] in temp:
                temp.remove(s[l])
                l+=1
            
            temp.add(s[i])

            if len(temp) > output:
                output = len(temp)

        return output