class Solution:
    def trap(self, height: List[int]) -> int:
        # area at i: min of height to left and right - own height

        prefix = []
        prefixMax = 0
        for h in height:
            prefix.append(prefixMax)
            prefixMax = max(h, prefixMax)
        
        suffix = [0 for _ in height]
        suffixMax = 0
        for i in range(len(height)):
            j = len(height) - 1 - i
            suffix[j] = suffixMax
            suffixMax = max(height[j], suffixMax)

        totArea = 0
        for i, h in enumerate(height):
            curr = min(prefix[i], suffix[i]) - h
            if curr < 0:
                curr = 0
            totArea += curr

        return totArea
            


            


        