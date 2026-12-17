class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        numsToIdx = {}

        for i, num in enumerate(nums):
            complement = target - num
            if complement in numsToIdx:
                return sorted([i, numsToIdx[complement]])
            else:
                numsToIdx[num] = i
