class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        distances = {} 
        distances[k] = 0

        minHeap = [(0, k)] # (distance, node)
        heapq.heapify(minHeap)

        while minHeap:
            curr = heapq.heappop(minHeap)
            curr_n = curr[1]
            curr_w = curr[0]
            for s, d, w in times:
                if s == curr_n:
                    new_w = curr_w + w
                    if d not in distances or new_w < distances[d]:
                        distances[d] = new_w
                        heapq.heappush(minHeap, (new_w, d))
        print(distances)

        if len(distances) != n:
            return -1

        return max(distances.values())
