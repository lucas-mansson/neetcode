class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) > 1:
            y = heapq.heappop_max(stones)
            x = heapq.heappop_max(stones)

            if x == y:
                continue
            
            newWeight = y - x if x < y else x - y
            heapq.heappush_max(stones, newWeight)
        
        return 0 if len(stones) == 0 else stones[0]