class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = {}
        for n in nums:
            if n in freqs:
                freqs[n] += 1
            else:
                freqs[n] = 1
        
        minHeap = []
        heapq.heapify(minHeap)

        for n in freqs.keys():
            pair = (freqs[n], n) # frequency, number
            heapq.heappush(minHeap, pair)

            while len(minHeap) > k:
                heapq.heappop(minHeap)
        
        return [n for _, n in minHeap]
                
                
        
