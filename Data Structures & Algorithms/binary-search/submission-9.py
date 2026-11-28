class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            currNum = nums[mid]
            if currNum == target:
                return mid
            elif currNum < target:
                left = mid + 1
            elif currNum > target:
                right = mid - 1

        return -1


        