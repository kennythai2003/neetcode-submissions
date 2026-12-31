class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Time complexity: O(n^2), where n = length of string
        # Space complexity: O(n), where n is the size of the hash set

        maxLength = 0

        # outer for loop to traverse the string
        for i in range(len(s)):

            # initialize a set to track what characters
            # that have been seen
            charset = set()
            for j in range(i, len(s)):

                # if the character has been seen, break the loop
                if s[j] in charset:
                    break

                # add the character to the set to track
                charset.add(s[j])

            # at the end of the inner for loop, set the max
            # to max of itself or the length of the set
            maxLength = max(maxLength, len(charset))
        
        return maxLength