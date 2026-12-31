class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Time complexity: O(n^2), where n = length of string
        # Space complexity: O(1)
        # first 
        maxLength = 0
        arr = list(s)

        for i in range(len(arr)):
            charset = set()
            for j in range(i, len(arr)):
                if arr[j] in charset:
                    break
                charset.add(arr[j])
            maxLength = max(maxLength, len(charset))
        
        return maxLength