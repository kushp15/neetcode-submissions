class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # new = prices.sort(reverse=True)
        # if new == prices:
        #     return 0

        max_v = max(prices)

        buy = prices[0]
        sell = 0

        profit = -1

        for i, a in enumerate(prices):

            if buy > -1:
                sell = a - buy
                if sell > profit:
                    print("sell", sell)
                    profit = sell

            print(a, max_v, buy)

            if a == max_v:
                continue
            elif a < max_v and buy > a:
                print("buy = ", a)
                buy = a
            
        return profit

        
        