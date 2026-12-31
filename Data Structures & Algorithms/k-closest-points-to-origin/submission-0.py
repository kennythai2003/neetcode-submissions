class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # input is a list of points
        # output is the K closest points to the origin

        # i can utilize a min-heap, adding the values based on a key (distance)
        
        # i need to iterate through 'points' and include their distance somehow

        dist_and_points = []
        for x, y in points:
            dist = math.sqrt(x ** 2 + y ** 2)
            dist_and_points.append([dist, [x, y]])

        heapq.heapify(dist_and_points)

        output = []
        for i in range(k):
            coord = heapq.heappop(dist_and_points)
            output.append(coord[1])
        
        return output


        # return heapq.nsmallest(k, dist_and_points)