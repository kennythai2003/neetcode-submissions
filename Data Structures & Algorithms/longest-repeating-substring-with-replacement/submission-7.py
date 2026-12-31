class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        maxLength = 0
        count = {}
        maxFreq = 0

        #  L  R
        # ABBCDABA
        # k = 2

        # maxFreq = 2
        # maxLength = 4
        # {
        #   A: 0
        #   B: 2
        #   C: 1
        #   D: 1
        # }


        for R in range(len(s)):
            count[s[R]] = count.get(s[R], 0) + 1
            maxFreq = max(maxFreq, count[s[R]])

            if (R - L + 1) - maxFreq <= k:
                maxLength = max(maxLength, R - L + 1)
            else:
                count[s[L]] -= 1
                L += 1
        
        return maxLength
        