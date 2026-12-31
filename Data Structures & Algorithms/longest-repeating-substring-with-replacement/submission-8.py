class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        maxLength = 0
        count = {}
        maxFreq = 0

        for R in range(len(s)):
            count[s[R]] = count.get(s[R], 0) + 1
            maxFreq = max(maxFreq, count[s[R]])

            while (R - L + 1) - maxFreq > k:
                count[s[L]] -= 1
                L += 1

            maxLength = max(maxLength, R - L + 1)
        
        return maxLength
        