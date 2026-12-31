class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Time complexity: O(n^2), where n = length of string
        # Space complexity: O(1)
        # first 

        maxLength = 0

        for i in range(len(s)):
            charset = set()
            for j in range(i, len(s)):
                if s[j] in charset:
                    break
                charset.add(s[j])
            maxLength = max(maxLength, len(charset))
        
        return maxLength