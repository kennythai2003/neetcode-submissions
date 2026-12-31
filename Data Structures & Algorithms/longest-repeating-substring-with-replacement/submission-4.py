class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        count = {}
        mostFreq = 0
        maxLength = 0

        for R in range(len(s)):
            count[s[R]] = count.get(s[R], 0) + 1
            mostFreq = max(mostFreq, count[s[R]])

            if (R - L + 1) - mostFreq <= k:
                maxLength = max(maxLength, R - L + 1)
            else:
                count[s[L]] -= 1
                L += 1

        return maxLength