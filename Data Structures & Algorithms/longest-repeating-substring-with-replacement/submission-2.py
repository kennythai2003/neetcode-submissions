class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxLength = 0
        for i in range(len(s)):
            count = {}
            maxFreq = 0
            for j in range(i, len(s)):
                count[s[j]] = count.get(s[j], 0) + 1
                maxFreq = max(maxFreq, count[s[j]])
                if (j - i + 1) - maxFreq <= k:
                    maxLength = max(maxLength, j - i + 1)
        return maxLength