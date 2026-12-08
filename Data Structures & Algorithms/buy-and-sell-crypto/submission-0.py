class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy_day=0
        max_profit=0
        for sell_day in range(1,len(prices)):
            if prices[sell_day] > prices[buy_day]:
                curr_profit = prices[sell_day] - prices[buy_day]
                max_profit= max(max_profit, curr_profit)
            else:
                buy_day= sell_day
             
        return max_profit

            