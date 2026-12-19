class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # find cut point
        low = 0
        high = len(nums) - 1

        if len(nums) == 1:
            return 0 if nums[0] == target else -1

        cutoff = -1
        while low <= high:
            mid = (low + high) // 2 

            if mid == len(nums) - 1:
                cutoff = len(nums) - 1
                break

            currNum = nums[mid]
            if nums[mid + 1] < currNum:
                cutoff = mid + 1
                break 
            elif nums[mid - 1] > currNum:
                cutoff = mid 
                break 
            else:
                if nums[low] < nums[mid]: #cut is between mid to right 
                    low = mid + 1
                else: #cut is between mid and left
                    high = mid
        
        # do binary search on each sub-array
        def binSearch(subarr):
            left, right = 0, len(subarr)-1
            while left <= right:
                mid = (left+right) // 2
                currNum = subarr[mid]
                if currNum == target:
                    return mid
                elif currNum > target:
                    right = mid - 1
                elif currNum < target:
                    left = mid + 1
            return -1

        print(cutoff)
        first = binSearch(nums[:cutoff])
        if first != -1:
            return first
        
        second = binSearch(nums[cutoff:])
        if second != -1:
            return second + cutoff
        
        return -1
