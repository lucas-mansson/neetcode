class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        distances = {}

        minHeap = [] # (distance, index)
        heapq.heapify(minHeap)
        distances[src] = 0
        heapq.heappush(minHeap, (0, src))

        while len(minHeap) > 0:
            currDist, currNode = heapq.heappop(minHeap)
            for u, v, weight in edges:
                if u != currNode:
                    continue

                newDist = currDist + weight
                if v not in distances or newDist < distances[v]:
                    distances[v] = newDist
                    heapq.heappush(minHeap, (newDist, v))

        for node in range(n):
            if node not in distances:
                distances[node] = -1

        return distances
