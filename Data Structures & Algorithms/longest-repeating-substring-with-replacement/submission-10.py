class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # set max length to be 0 first
        maxLength = 0

        # iterate through the entire array
        for i in range(len(s)):
            # reset hash map and most frequent character
            count = {}
            mostFreq = 0
            # iterate through the shorter array
            for j in range(i, len(s)):
                count[s[j]] = count.get(s[j], 0) + 1
                mostFreq = max(mostFreq, count[s[j]])
                if (j - i + 1) - mostFreq <= k:
                    maxLength = max(maxLength, j - i + 1)

        return maxLength