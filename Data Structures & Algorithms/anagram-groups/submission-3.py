class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            sMap = [0] * 26
            for c in s:
                sMap[ord(c) - ord('a')] += 1
            res[tuple(sMap)].append(s)
        
        return list(res.values())