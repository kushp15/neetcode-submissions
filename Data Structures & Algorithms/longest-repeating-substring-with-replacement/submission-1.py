class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        max_count = 0  # Most frequent character count in current window
        count = {}
        output = 0

        for r in range(len(s)):
            
            count[s[r]] = count.get(s[r], 0) + 1

            max_count = max(max_count, count[s[r]])

            # If more than k characters need to be replaced, shrink window
            if (r - l + 1) - max_count > k:
                count[s[l]] -= 1
                l += 1

            output = max(output, r - l + 1)

        return output
