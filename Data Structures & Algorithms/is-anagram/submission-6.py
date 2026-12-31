class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        count_s = {}
        count_t = {}

        for i in range(len(s)):
            # add to count_s
            count_s[s[i]] = count_s.get(s[i], 0) + 1

            # add to count_t
            count_t[t[i]] = count_t.get(t[i], 0) + 1

        return count_s == count_t