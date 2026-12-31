class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []

        for x, y in points:
            dist = x ** 2 + y ** 2
            minHeap.append([dist, x, y])
        
        heapq.heapify(minHeap)

        output = []
        for i in range(k):
            dist, x, y = heapq.heappop(minHeap)
            output.append([x, y])

        return output