class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # brute force
        """
        maxProfit = 0
        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                maxProfit = max(maxProfit, prices[j] - prices[i])
                if maxProfit == 6:
                    print("i", i, "j:", j)
        """
        # sliding window?
        maxProfit = 0
        minBuy = prices[0]
        for i in range(1, len(prices)):
            sellPrice = prices[i]
            maxProfit = max(maxProfit, sellPrice - minBuy)
            minBuy = min(minBuy, sellPrice)
    
        return maxProfit

        