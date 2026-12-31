class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        count = {}
        count[s[0]] = 1
        mostFreq = 1
        maxLength = 1

        # LR
        # ABCDEFG

        for R in range(1, len(s)):
            count[s[R]] = count.get(s[R], 0) + 1
            mostFreq = max(mostFreq, count[s[R]])

            if (R - L + 1) - mostFreq <= k:
                maxLength = max(maxLength, R - L + 1)
            else:
                count[s[L]] -= 1
                L += 1

        return maxLength