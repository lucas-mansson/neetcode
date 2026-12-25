class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        heapq.heapify(heap) # (distance, index)

        for i, p in enumerate(points):
            distance = math.sqrt((p[0]-0)**2 + (p[1]-0)**2) 
            heapq.heappush(heap, (abs(distance), p))

        return [heapq.heappop(heap)[1] for _ in range(k)]

    

