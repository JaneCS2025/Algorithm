"""
Example 1:

Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.
Example 2:

Input: prices = [7,6,4,3,1]
Output: 0
Explanation: In this case, no transactions are done and the max profit = 0.


"""


def maxProfit(prices):
    minprice = float('inf')
    best = 0

    for x in prices:
        if x < minprice:
            minprice = x
        best = max(best, x-minprice)

    return best    

print(maxProfit([7,1,5,3,6,4]))