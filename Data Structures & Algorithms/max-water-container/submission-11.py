class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Brute force
        """
        maximum = 0
        for i in range(len(heights)):
            for j in range(i + 1, len(heights)):
                base = j - i
                height = min(heights[i], heights[j])
                area = base * height
                maximum = max(area, maximum)
        """
        # 2 ptr
        left = 0
        right = len(heights) - 1

        maximum = 0
        while left < right:
            base = right - left
            leftHeight = heights[left]
            rightHeight = heights[right]
            height = min(leftHeight, rightHeight)
            area = base * height
            maximum = max(area, maximum)

            # move smaller ptr
            if leftHeight < rightHeight:
                left += 1
            else:
                right -= 1

        return maximum

        
        