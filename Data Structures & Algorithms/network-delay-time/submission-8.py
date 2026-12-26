class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        distances = {}
        distances[k] = 0

        minHeap = []
        heapq.heapify(minHeap)

        start = (0, k) # distance, index
        heapq.heappush(minHeap, start)
        while len(minHeap) > 0:
            currDist, currNode = heapq.heappop(minHeap)
             
            for sourceNode, destNode, weight in times:
                if sourceNode != currNode:
                    continue
                
                newDist = currDist + weight
                if destNode not in distances or newDist < distances[destNode]:
                    distances[destNode] = newDist
                    heapq.heappush(minHeap, (newDist, destNode))

        print(distances)
        return max(distances.values()) if len(distances) == n else -1        


            


