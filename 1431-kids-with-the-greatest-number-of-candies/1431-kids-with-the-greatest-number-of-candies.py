class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        result=[False]*len(candies)
        maxCan=max(candies)
        for i in range(len(candies)):
            if candies[i]+extraCandies>=maxCan:
                result[i]=True

        return result
        