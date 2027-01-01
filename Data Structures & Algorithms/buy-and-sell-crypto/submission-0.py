class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        max_profit = 0

        for i in range(len(prices)):
            if prices[l] < prices[i]:
                max_profit = max(max_profit, prices[i] - prices[l])
            else:
                l = i
        
        return max_profit

                
