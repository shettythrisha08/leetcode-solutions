class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        counter=0
        for i in range(len(nums)):
            if len(str(nums[i]))%2==0:
                counter+=1
        return counter
