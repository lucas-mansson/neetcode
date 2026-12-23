class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # brute force
        maxProfit = 0
        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                maxProfit = max(maxProfit, prices[j] - prices[i])
                if maxProfit == 6:
                    print("i", i, "j:", j)
    
        return maxProfit

        