class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # solution 1: sort list
        nums.sort(reverse=True)
        return nums[k - 1]


        # solution 2: dont sort
        