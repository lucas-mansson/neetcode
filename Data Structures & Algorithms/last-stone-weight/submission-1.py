class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stoneMaxHeap = stones
        heapq.heapify_max(stoneMaxHeap)

        while len(stoneMaxHeap) > 1:
            y = heapq.heappop_max(stoneMaxHeap)
            x = heapq.heappop_max(stoneMaxHeap)
            print("y = ", y)
            print("X = ", x)

            if x == y:
                continue

            newWeight = y - x
            if newWeight > 0:
                heapq.heappush_max(stoneMaxHeap, y - x)
        
        if len(stoneMaxHeap) == 0:
            return 0

        return stoneMaxHeap[0]
