class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        least = float("inf")
        result = 0

        if not prices:
            return 0

        for price in prices:
            least = min(price, least)
            result = max(price - least, result)

        return result


        