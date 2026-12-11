class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        j = 1
        maxProfit = 0


        while j < len(prices):
            if prices[i] > prices[j]:
                i = j
            else:
                profit = prices[j] - prices[i]
                if profit > maxProfit:
                    maxProfit = profit
            j += 1
        
        return maxProfit