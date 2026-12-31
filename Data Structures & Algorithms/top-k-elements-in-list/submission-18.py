class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_map = {}
        for n in nums:
            num_map[n] = 1 + num_map.get(n, 0)
        
        freq = [[] for i in range(len(nums) + 1)]
        for i, n in num_map.items():
            freq[n].append(i)

        res = []
        for i in range(len(freq) - 1, -1, -1):
            for j in freq[i]:
                res.append(j)
                if len(res) == k:
                    return res