class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        maxLength = 0

        for i in range(len(s)):
            count = {}
            mostFreq = 0
            for j in range(i, len(s)):
                count[s[j]] = count.get(s[j], 0) + 1
                mostFreq = max(mostFreq, count[s[j]])
                if (j - i + 1) - mostFreq <= k:
                    maxLength = max(maxLength, j - i + 1)

        return maxLength