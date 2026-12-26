class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        mini = float('inf')
        for x in prices:
            mini = min(x, mini)
            profit = max(profit, x - mini)
        
        return profit
        