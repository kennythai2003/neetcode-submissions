class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:

            char_list = 26 * [0]
            for c in s:
                char_list[ord(c) - ord('a')] += 1
            
            res[tuple(char_list)].append(s)
        
        return list(res.values())