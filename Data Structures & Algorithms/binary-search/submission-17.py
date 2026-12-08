class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1

        while low <= high:
            mid = (low + high) // 2

            curr = nums[mid]
            if curr < target:
                low = mid + 1
            elif curr > target:
                high = mid - 1
            else:
                return mid

        return -1



        