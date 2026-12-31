class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # time complexity: O(n), where n is the length of the string
        # space complexity: O(n) for the hash set, where n is the
        #   amount of unique characters in the string
        maxLength = 0
        seen = set()

        # initialize a left pointer
        L = 0

        # iterate through the string with the right pointer
        for R in range(len(s)):

            # we need a while loop because the longest substring
            # must be contiguous. we can't just remove the leftmost
            while s[R] in seen:
                # this works because we assume that all of the
                # characters are unique
                print(f'removing {s[L]}')
                seen.remove(s[L])
                L += 1
        
            # only adds unique characters!
            print(f'adding {s[R]}')
            seen.add(s[R])

            # set the max length to the max of the two
            maxLength = max(maxLength, len(seen))
        
        return maxLength