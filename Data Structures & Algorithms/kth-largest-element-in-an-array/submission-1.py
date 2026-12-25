class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # solution 1: sort list
        """
        nums.sort(reverse=True)
        return nums[k - 1]
        """

        # solution 2: dont sort, use priority queue
        #idea: keep a minHeap of k elements max
        # smallest element in this will be k:th largest
        minHeap = []
        heapq.heapify(minHeap)
        for n in nums:
            heapq.heappush(minHeap, n)
            while len(minHeap) > k:
                heapq.heappop(minHeap)

        return minHeap[0]

        
        