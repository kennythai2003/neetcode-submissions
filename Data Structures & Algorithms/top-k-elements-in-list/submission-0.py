class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        tmp = Counter(nums).most_common(k)
        output = []
        for i in range(k):
            output.append(tmp[i][0])
        return output