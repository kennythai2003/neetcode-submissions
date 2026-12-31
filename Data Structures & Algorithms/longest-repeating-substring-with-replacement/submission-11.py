class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L, maxLength, mostFreq = 0, 0, 0
        count = {}

        for R in range(len(s)):
            count[s[R]] = count.get(s[R], 0) + 1
            mostFreq = max(mostFreq, count[s[R]])

            while (R - L + 1) - mostFreq > k:
                count[s[L]] -= 1
                L += 1
            
            maxLength = max(maxLength, R - L + 1)

        return maxLength